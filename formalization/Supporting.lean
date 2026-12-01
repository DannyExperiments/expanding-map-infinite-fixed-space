import Std

theorem inverseBranchCancellation {Base Cover Value : Type}
    (φ : Cover → Base) (s₁ s₂ : Base → Cover) (field : Base → Value)
    (h₁ : ∀ y, φ (s₁ y) = y) (h₂ : ∀ y, φ (s₂ y) = y) (y : Base) :
    field (φ (s₁ y)) = field (φ (s₂ y)) := by
  rw [h₁, h₂]

theorem slidingSumBound (head tail replacement : Nat) (h : head ≤ replacement) :
    head + tail ≤ tail + replacement := by
  omega

#print axioms inverseBranchCancellation
#print axioms slidingSumBound
