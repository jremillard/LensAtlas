# Zemax: not run yet

A Zemax file of every lens, ready for someone who has Zemax and wants to run it as a baseline.
There are no results here, and none of the files has been opened in Zemax itself.

**These files are not the source of the lenses.** That is the `lens.md` below `designs/`, together with
the patent or paper it was written from. The Zemax files are made from it. If they differ, correct the
Zemax file. Never copy numbers from a Zemax file into a `lens.md`.

## Files

```
US/9766/US9766443B2/fig-3.zmx                       one lens, all its zoom or focus positions
US/9766/US9766443B2/US9766443B2.agf                 glasses that this patent specifies
US/10031/US10031322B2/US10031322B2-coating.dat      coatings that this patent specifies
```

The path of a file is the path of its lens below `designs/`, as for the other packages. Most sources need
only the `.zmx` files. A lens that needs an `.agf` or a coating file says so in its notes.

- **Glasses do not depend on a built-in glass database.** Every glass that a lens names is in the `.agf` beside
  it, and the lens uses no other catalog. If the source prints refractive indices, the glass has them, to
  the printed digits. If it only names the glass, the `.agf` has the formula of the maker's catalog.
- Most sources print only an index and an Abbe number. These two numbers are then in the lens file itself
  (a Zemax model glass) and no glass is named. If the index is at another line, the glass is in the `.agf`,
  because a model glass can only hold an index at the d line.
- Coatings are included if the source gives the layers. If it only says that a surface is coated, or nothing,
  the surface has no coating.
- If the source does not give the stop, the aperture or the field, the notes of the file say so.
- The lenses of the LensLibrary by Nathan Hagen are its own Zemax files, some with corrections that their
  notes name. See [NOTICE.md](../../../NOTICE.md).

## How to run them

1. Copy the `.agf` files to the glass catalog folder of Zemax and the `-coating.dat` files to its coating
   folder.
2. Rename the folder `not-run` to the version of Zemax that you use.
3. Compare with the expected results in each `lens.md`, and save the results as
   [INSTRUCTIONS.md](../../INSTRUCTIONS.md) describes. `run.py` can't start Zemax.
