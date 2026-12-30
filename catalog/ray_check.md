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
  half and 0.7 of the field, and at its edge; the largest of all zoom positions whose aperture and field are printed.

`sharp` does not prove a table. A wrong last digit is often too small to see.

## How a misprint was proved

A value was changed only when the patent itself speaks for it: the text prints another number, or one single digit, sign or power
of ten makes printed numbers of the same lens agree to their last digit, or makes the light sharp over the whole field and at
every zoom position while no other single change comes close. A lens was never changed only because TrueRay disagrees.

To test the check itself, 1,500 lenses that agree were broken on purpose, one fault each. The printed values alone show these
shares of the faults:

| fault | first digit | second | third | fourth |
|---|---|---|---|---|
| radius | 100 % | 85 % | 53 % | 4 % |
| thickness | 74 % | 48 % | 21 % | 0 % |
| index | 95 % | 85 % | 46 % | 6 % |

A wrong sign of a radius shows in 99 % of the lenses, a wrong sign or power of ten of an aspheric term only in 7 to 12 %. For the
aspheric terms the rays are needed.
