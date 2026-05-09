/* Task 3c - Full Family Tree */

/* FACTS */
parent(george, michael).
parent(george, susan).
parent(grace, michael).
parent(grace, susan).
parent(michael, james).
parent(michael, emma).
parent(sarah, james).
parent(sarah, emma).
parent(susan, oliver).
parent(susan, lily).
parent(david, oliver).
parent(david, lily).
parent(james, noah).
parent(emma, sophie).
parent(oliver, jack).
parent(lily, rose).

male(george).
male(michael).
male(james).
male(oliver).
male(noah).
male(jack).
male(david).

female(grace).
female(susan).
female(sarah).
female(emma).
female(lily).
female(sophie).
female(rose).

/* RULES */
grandparent(X, Z) :- parent(X, Y), parent(Y, Z).

grandchild(X, Z) :- parent(Z, Y), parent(Y, X).

sibling(X, Y) :- parent(Z, X), parent(Z, Y), X \= Y.

uncle(X, Y) :- parent(Z, Y), sibling(X, Z), male(X).

aunt(X, Y) :- parent(Z, Y), sibling(X, Z), female(X).

cousin(X, Y) :- parent(A, X), parent(B, Y), sibling(A, B).