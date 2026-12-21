import torch
import torch.nn as nn
import math

def scaled_dot_product_attention(Q, K, V, causal=False):
    # Compute Query-Key similarity scores
    scores = torch.matmul(Q, K.transpose(-2, -1))

    # Scale scores by square root of key dimension
    d_k = Q.size(-1)
    scores = scores / math.sqrt(d_k)

    # Optional causal mask prevents attending to future tokens
    if causal:
        q_len, k_len = Q.size(-2), K.size(-2)
        mask = torch.triu(
            torch.ones(q_len, k_len, device=Q.device, dtype=torch.bool),
            diagonal=1 + max(0, k_len - q_len)
        )
        scores = scores.masked_fill(mask, float("-inf"))

    attention_weights = torch.softmax(scores, dim=-1)
    output = torch.matmul(attention_weights, V)
    return output, attention_weights


class MultiHeadAttention(nn.Module):
    def __init__(self, embed_dim, num_heads):
        super().__init__()
        assert embed_dim % num_heads == 0, "embed_dim must be divisible by num_heads"

        self.embed_dim = embed_dim
        self.num_heads = num_heads
        self.head_dim = embed_dim // num_heads

        self.W_Q = nn.Linear(embed_dim, embed_dim)
        self.W_K = nn.Linear(embed_dim, embed_dim)
        self.W_V = nn.Linear(embed_dim, embed_dim)
        self.W_O = nn.Linear(embed_dim, embed_dim)

    def forward(self, x, causal=False):
        batch_size, seq_len, _ = x.shape

        Q = self.W_Q(x)
        K = self.W_K(x)
        V = self.W_V(x)

        # Split embeddings into attention heads
        Q = Q.view(batch_size, seq_len, self.num_heads, self.head_dim).transpose(1, 2)
        K = K.view(batch_size, seq_len, self.num_heads, self.head_dim).transpose(1, 2)
        V = V.view(batch_size, seq_len, self.num_heads, self.head_dim).transpose(1, 2)

        attention_output, attention_weights = scaled_dot_product_attention(
            Q, K, V, causal=causal
        )

        # Concatenate heads and apply final projection
        attention_output = attention_output.transpose(1, 2).contiguous()
        attention_output = attention_output.view(batch_size, seq_len, self.embed_dim)
        output = self.W_O(attention_output)
        return output, attention_weights


if __name__ == "__main__":
    torch.manual_seed(42)

    # Scaled Dot-Product Attention
    Q = torch.randn(1, 3, 4)
    K = torch.randn(1, 3, 4)
    V = torch.randn(1, 3, 4)

    output, weights = scaled_dot_product_attention(Q, K, V)

    print("Scaled Dot-Product Attention")
    print("--------------------------------")
    print("Query Shape:", Q.shape)
    print("Key Shape:", K.shape)
    print("Value Shape:", V.shape)
    print("\\nAttention Weights:")
    print(weights)
    print("\\nAttention Output:")
    print(output)
    print("\\nOutput Shape:", output.shape)

    # Multi-Head Attention
    print("\\nMulti-Head Attention")
    print("--------------------------------")
    embed_dim = 8
    num_heads = 2
    x = torch.randn(1, 3, embed_dim)

    mha = MultiHeadAttention(embed_dim, num_heads)
    mha_output, mha_weights = mha(x)

    print("Input Shape:", x.shape)
    print("Number of Heads:", num_heads)
    print("Attention Weights Shape:", mha_weights.shape)
    print("\\nMulti-Head Attention Output:")
    print(mha_output)
    print("\\nOutput Shape:", mha_output.shape)

    # Additional causal-mask and shape checks
    _, causal_weights = scaled_dot_product_attention(Q, K, V, causal=True)
    future_mask = torch.triu(torch.ones(3, 3, dtype=torch.bool), diagonal=1)
    assert torch.allclose(
        causal_weights[0][future_mask],
        torch.zeros_like(causal_weights[0][future_mask]),
        atol=1e-6
    )
    assert output.shape == (1, 3, 4)
    assert weights.shape == (1, 3, 3)
    assert mha_output.shape == (1, 3, 8)
    assert mha_weights.shape == (1, 2, 3, 3)
    print("\\nAll shape and causal-mask tests passed!")
