/* Task 3b - Basic Prolog Family Program */

/* ── FACTS: Define family members──── */
parent(tom, bob).
parent(tom, liz).
parent(bob, ann).
parent(bob, pat).
parent(pat, jim).

male(tom).
male(bob).
male(pat).
male(jim).

female(liz).
female(ann).

/* ── RULES ──── */

% Father: male parent
father(X, Y) :- parent(X, Y), male(X).

% Mother: female parent
mother(X, Y) :- parent(X, Y), female(X).

% Grandparent: parent of a parent
grandparent(X, Z) :- parent(X, Y), parent(Y, Z).

% Sibling: same parent, different person
sibling(X, Y) :- parent(Z, X), parent(Z, Y), X \= Y.

% Ancestor: recursive - parent or parent of ancestor
ancestor(X, Y) :- parent(X, Y).
ancestor(X, Y) :- parent(X, Z), ancestor(Z, Y).