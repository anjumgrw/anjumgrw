from __future__ import annotations

from app.domain.interfaces import BiometricVerifier


class BasicBiometricVerifier(BiometricVerifier):
    """Starter verifier.

    In production, replace with provider-based liveness + embedding match.
    """

    def verify(self, claimed_template_hash: str, stored_template_hash: str, liveness_token: str) -> bool:
        return claimed_template_hash == stored_template_hash and bool(liveness_token.strip())
