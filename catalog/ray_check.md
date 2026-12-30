# Check of all lenses with TrueRay

TrueRay is an exact ray tracer. Its repository has an input file for every lens here, in `benchmarks/lensatlas/lenses/`, with the same
path as here. Three lists hold what came out:

- [ray_checked.csv](ray_checked.csv): one line for each lens, what was compared and what the result was.
- [ray_open.csv](ray_open.csv): every printed number that TrueRay does not reach, and every lens that is not sharp or stops its
  light although the table says it should pass. `in_notes` says whether the notes of the lens already name it. Nothing on this list
  was changed to make it fit.
- [corrections.csv](corrections.csv): every value that this check changed, with the old value, the new value, the reason and the
  evidence. The notes of the lens say the same.

## What was compared

| check | what it finds |
|---|---|
| Each radius, thickness, index, Abbe number and aspheric term with the text of the patent | reading faults |
| The spaces, F-numbers, field angles and focal lengths of each zoom position with the text | reading faults |
| Printed focal lengths, back focuses, magnifications, image heights with the calculated ones | wrong radii, thicknesses and indices |
| Printed focal lengths of single lenses and of the groups of a zoom lens | the same, and in which group |
| Printed total lengths with the sum of the thicknesses | wrong thicknesses |
| Half field angles of the positions of a zoom lens against each other | full angles taken as half angles |
| Abbe numbers with those that all other patents print for the same index, and with the color of the lens | wrong Abbe numbers, which no other check sees |
| Lenses that two patents print, number by number | misprints in one of the two |
| Rays through the whole aperture, over the whole field, at every zoom position | wrong aspheric terms, a stop in the wrong place |

## What the columns of ray_checked.csv mean

- `printed_values`: `agrees` if every printed number that TrueRay can calculate comes out within its tolerance, `differs` if at
  least one does not, `nothing to compare` if the patent prints none.
- `rays`: `sharp` if the light spots inside the field are smaller than 1 % of the height of the picture, otherwise `blurred`.
  `light stopped` means that light from a part of the field misses a surface or is reflected totally. `stop not given` behind it
  means that the patent does not say where the stop is, so the fault can be our choice of it. `aperture not given`: the patent
  prints none for this lens, so nothing can be said.
- `values_...`, `groups_...`, `lengths_...`: how many printed numbers agree and how many don't. `lengths_other` are mostly other
  definitions of the length, such as with or without a glass plate.
- `spot_middle_um`, `spot_inside_um`, `spot_edge_um`: radius (root mean square) of the light spot in micrometers in the middle, at
  half and 0.7 of the field, and at its edge; the largest of all zoom positions whose aperture and field are printed. Near settings
  of a lens count only if their own aperture and field are printed, because most lenses are stopped down there.

- `why_not_sharp`: what a second trace says about a lens that is `blurred` or `light stopped`.
  - `only the outer rays`: with half the beam width the lens is sharp over the field. So the table is right, except perhaps the
    highest aspheric terms. Most patents do not print how wide each lens is, and then rays count that the real lens cuts off at a rim.
  - `indices with two decimals`: the patent rounds its glass so much that no sharp picture can come out.
  - `terms with few digits`: the patent prints the high aspheric terms with so few digits that the height of a surface is unsure
    by more than 2 micrometers near its edge.
  - empty: not explained. These are the lenses where a fault in the table is most likely.

`sharp` does not prove a table. A wrong last digit is often too small to see.

## How a misprint was proved

A value was changed only when the patent itself speaks for it: the text prints another number, or one single digit, sign or power
of ten makes printed numbers of the same lens agree to their last digit, or makes the light sharp over the whole field and at
every zoom position while no other single change comes close. A lens was never changed only because TrueRay disagrees.

An Abbe number was changed only when it is rare for its index, one digit away from the usual one, and the lens has less color with
the usual one. The other rare Abbe numbers are in `ray_open.csv`: some are misprints, others are plastics or made-up glasses. Where
two patents print the same lens with different numbers, the number was taken with which the printed focal lengths come out or the
light is sharper; if neither speaks clearly, both stay as printed.

To test the check itself, 1,500 lenses that agree were broken on purpose, one fault each. These shares of the faults show, first
by the printed values alone, then by the rays alone (a light spot more than doubles, or light is stopped), then by either:

| fault | printed values | rays | either |
|---|---|---|---|
| sign of a radius | 98 % | 97 % | 99 % |
| radius, 1st, 2nd, 3rd, 4th digit | 100, 85, 54, 4 % | 100, 80, 54, 13 % | 100, 92, 63, 15 % |
| thickness, 1st, 2nd, 3rd, 4th digit | 74, 47, 21, 0 % | 83, 55, 21, 5 % | 88, 65, 30, 5 % |
| index, 1st, 2nd, 3rd, 4th decimal | 94, 84, 46, 6 % | 94, 78, 44, 7 % | 98, 87, 58, 10 % |
| sign of an aspheric term | 6 % | 88 % | 88 % |
| power of ten of an aspheric term | 12 % | 81 % | 82 % |

The shares for the rays are an upper limit: here the sharp lens was known, while a real table can only be compared with what is usual.

## Corrections made before this check

`corrections.csv` begins with this check. What the second check of each lens corrected before is in `checked.csv`: one line per
lens, with the names of the corrected fields and a remark, but without the old numbers.
