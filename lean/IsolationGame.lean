import Std

/-!
# A nine-vertex counterexample in the Staller-start isolation game

A move at v deletes the surviving edges with an endpoint in the closed
neighborhood of v. Staller maximizes the number of moves and Dominator minimizes
it. The last section proves the exact value and refutes the unrounded upper bound.

The cycle vertices c₀,…,c₅ of the paper have labels 0,…,5 here. The triangle
vertices a, b, z have labels 6, 7, 8. All computation is checked by the kernel.
-/

namespace IsolationGame

/-! ## Finite graphs and walks -/

abbrev Edge (n : Nat) := Fin n × Fin n

/-- A list of undirected edges. Adjacency reads each pair in either order. -/
structure Graph (n : Nat) where
  edges : List (Edge n)

def Graph.adjacent (G : Graph n) (u v : Fin n) : Bool :=
  G.edges.contains (u, v) || G.edges.contains (v, u)

def Graph.degree (G : Graph n) (u : Fin n) : Nat :=
  ((List.finRange n).filter (G.adjacent u)).length

/-- With adjacency interpreted as undirected, simplicity rules out loops. -/
def Graph.Simple (G : Graph n) : Prop := ∀ v, G.adjacent v v = false

/-- A walk of any finite length, including the empty walk at a vertex. -/
inductive Walk (G : Graph n) : Fin n → Fin n → Prop where
  | stay (u) : Walk G u u
  | step {u v w} : Walk G u v → G.adjacent v w = true → Walk G u w

def Graph.Connected (G : Graph n) : Prop := ∀ u v, Walk G u v

theorem Walk.join {G : Graph n} {u v w} (p : Walk G u v) (q : Walk G v w) :
    Walk G u w := by
  induction q with
  | stay => exact p
  | step _ edge ih => exact .step ih edge

theorem Graph.adjacent_comm (G : Graph n) (u v : Fin n) :
    G.adjacent u v = G.adjacent v u := Bool.or_comm _ _

theorem Walk.reverse {G : Graph n} {u v} (p : Walk G u v) : Walk G v u := by
  induction p with
  | stay => exact .stay _
  | step _ edge ih =>
    rw [Graph.adjacent_comm] at edge
    exact (Walk.step (.stay _) edge).join ih

/-! ## Legal moves and optimal length -/

/-- The list at v contains exactly the edges removed by a move at v. -/
def Graph.hitBy (G : Graph n) (v : Fin n) : List (Edge n) :=
  let covers := fun u => u == v || G.adjacent v u
  G.edges.filter fun (a, b) => covers a || covers b

def Graph.moveEffects (G : Graph n) : List (List (Edge n)) :=
  (List.finRange n).map G.hitBy

inductive Player where
  | staller
  | dominator
  deriving DecidableEq

def Player.other : Player → Player
  | .staller => .dominator
  | .dominator => .staller

/-- Choose the optimal continuation length and count the current move.
    An empty list means that play has ended. -/
def Player.countMove (p : Player) : List Nat → Nat
  | [] => 0
  | x :: xs => 1 + xs.foldl (if p == .staller then max else min) x

/-- Only moves that remove a surviving edge are legal. -/
def successors {α : Type} [BEq α] (effects : List (List α)) :
    List α → List (List α)
  | [] => []
  | e :: es =>
    let remaining := e :: es
    let options := effects.map fun hit => remaining.filter fun x => !hit.contains x
    options.filter fun next => next.length < remaining.length

private theorem shorter {α : Type} [BEq α] {effects : List (List α)} {edges child : List α}
    (h : child ∈ successors effects edges) : child.length < edges.length := by
  cases edges with
  | nil => simp [successors] at h
  | cons e es => exact of_decide_eq_true (List.mem_filter.mp h).2

/-- Structural recursion with a move budget. Below we prove that a budget equal
    to the number of surviving edges suffices at every position. -/
def lengthWithFuel {α : Type} [BEq α] (effects : List (List α)) :
    Nat → Player → List α → Nat
  | 0, _, _ => 0
  | fuel + 1, p, edges =>
    p.countMove ((successors effects edges).map (lengthWithFuel effects fuel p.other))

theorem fuel_suffices {α : Type} [BEq α] (effects : List (List α))
    (fuel extra : Nat) (p : Player) (edges : List α) (bound : edges.length ≤ fuel) :
    lengthWithFuel effects (fuel + extra) p edges = lengthWithFuel effects fuel p edges := by
  induction fuel generalizing edges p with
  | zero =>
    cases edges with
    | nil => cases extra <;> rfl
    | cons => simp at bound
  | succ fuel ih =>
    simp only [Nat.succ_add, lengthWithFuel]
    apply congrArg p.countMove
    apply List.map_congr_left
    intro child mem
    apply ih
    have h := shorter mem
    omega

/-- The exact minimax length from any residual list of edges. -/
def value {α : Type} [BEq α] (effects : List (List α)) (p : Player) (edges : List α) : Nat :=
  lengthWithFuel effects edges.length p edges

/-- The exact value obeys the game rule with no move budget in the equation. -/
theorem value_eq_optimal_move {α : Type} [BEq α] (effects : List (List α))
    (p : Player) (edges : List α) :
    value effects p edges =
      p.countMove ((successors effects edges).map (value effects p.other)) := by
  unfold value
  rw [← fuel_suffices effects edges.length 1 p edges (Nat.le_refl _)]
  simp only [lengthWithFuel]
  apply congrArg p.countMove
  apply List.map_congr_left
  intro child mem
  have lt := shorter mem
  have eqn : edges.length = child.length + (edges.length - child.length) := by omega
  conv => lhs; rw [eqn]
  exact fuel_suffices effects _ _ _ _ (Nat.le_refl _)

def Graph.stallerLength (G : Graph n) : Nat := value G.moveEffects .staller G.edges

/-! ## The triangle joined to the six-cycle -/

abbrev a : Fin 9 := 6
abbrev b : Fin 9 := 7
abbrev z : Fin 9 := 8

def exampleGraph : Graph 9 where
  edges := [(0,1), (1,2), (2,3), (3,4), (4,5), (5,0),
            (a,b), (b,z), (z,a), (a,0)]

theorem example_simple : exampleGraph.Simple := by
  unfold Graph.Simple
  decide

theorem example_minimum_degree : (∀ v, 2 ≤ exampleGraph.degree v) ∧
    exampleGraph.degree z = 2 := by decide

/-- Concrete walks to the junction c₀ certify connectedness. -/
private theorem fromJunction (v : Fin 9) : Walk exampleGraph 0 v := by
  have edge {a b : Fin 9} (p : Walk exampleGraph 0 a)
      (h : exampleGraph.adjacent a b = true) : Walk exampleGraph 0 b := .step p h
  have p0 : Walk exampleGraph 0 0 := .stay _
  have p1 : Walk exampleGraph 0 1 := edge p0 (by decide)
  have p2 : Walk exampleGraph 0 2 := edge p1 (by decide)
  have p3 : Walk exampleGraph 0 3 := edge p2 (by decide)
  have p5 : Walk exampleGraph 0 5 := edge p0 (by decide)
  have p4 : Walk exampleGraph 0 4 := edge p5 (by decide)
  have pa : Walk exampleGraph 0 6 := edge p0 (by decide)
  have pb : Walk exampleGraph 0 7 := edge pa (by decide)
  have pz : Walk exampleGraph 0 8 := edge pa (by decide)
  have casesV : v = 0 ∨ v = 1 ∨ v = 2 ∨ v = 3 ∨ v = 4 ∨ v = 5 ∨ v = 6 ∨ v = 7 ∨ v = 8 := by
    revert v
    decide
  rcases casesV with h|h|h|h|h|h|h|h|h <;> subst v <;> assumption

theorem example_connected : exampleGraph.Connected :=
  fun u v => (fromJunction u).reverse.join (fromJunction v)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem example_staller_length : exampleGraph.stallerLength = 4 := by decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
/-- After Staller opens at z, exactly three further moves are forced under
    optimal play, with Dominator to move. -/
theorem opening_at_z :
    let remaining := exampleGraph.edges.filter fun e => !(exampleGraph.hitBy z).contains e
    remaining ∈ successors exampleGraph.moveEffects exampleGraph.edges ∧
      value exampleGraph.moveEffects .dominator remaining = 3 := by decide

/-- The new residual board after a particular move in the example. -/
private def play (v : Fin 9) (board : List (Edge 9)) : List (Edge 9) :=
  board.filter fun e => !(exampleGraph.hitBy v).contains e

/-- The response table of Theorem 1 in the paper. If Dominator takes cᵢ,
    Staller takes cᵢ₊₁ (subscripts modulo six). His only other legal reply is a,
    which she answers with c₁. Both moves must be legal and a cycle edge survives. -/
theorem response_table :
    let afterZ := play z exampleGraph.edges
    ∀ d : Fin 9, (play d afterZ).length < afterZ.length →
      let afterD := play d afterZ
      let reply : Fin 9 := if d.val < 6 then ⟨(d.val + 1) % 6, by omega⟩ else 1
      let afterReply := play reply afterD
      (d.val < 6 ∨ d = a) ∧ afterReply.length < afterD.length ∧
        (afterReply.any fun e => e.1.val < 6 && e.2.val < 6) = true := by
  decide

/-- The negation of the conjectured Staller-start bound, even when restricted
    to connected simple graphs. Multiplication by seven clears the denominator. -/
theorem refutes_staller_start_bound :
    ¬ (∀ (n : Nat) (G : Graph n), G.Simple → G.Connected →
        (∀ v, 2 ≤ G.degree v) → 7 * G.stallerLength ≤ 3 * n) := by
  intro bound
  have bad := bound 9 exampleGraph example_simple example_connected example_minimum_degree.1
  rw [example_staller_length] at bad
  omega

end IsolationGame
