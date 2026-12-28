# Anamorphic cinema projection lens

- lens: US6310731B1/table-1
- source: US6310731B1
- example: Table I (FIG. 2)
- type: anamorphic projection lens
- elements: 10
- surfaces: sphere, cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.6 and 31.5
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: AI

## Description

A projection lens by Schneider for wide-screen (Cinemascope) film, on which the picture is
squeezed sideways by a factor of about two. In front is an attachment of four cylindrical lenses,
two cemented pairs far apart, which have power in the horizontal direction only. Behind it is an
ordinary objective with spherical surfaces. The focal length is therefore 31.5 across the picture
and 60.6 along its height, and both directions must focus on the same film.

![FIG. 2](../figures/fig-2.png)

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface. The surfaces run from the screen to the film.
- Index and Abbe number are at the e line (546.1 nm).
- "cylinder X": curved in the horizontal XZ plane, flat in the vertical YZ plane. The patent marks
  the cylinders with a star and does not print their direction. It follows from the shorter
  horizontal focal length.

## System

- The screen is far away. Object at infinity.
- Stop: not given. Use surface 12, in the middle of the objective. No expected value depends on it.
- F-number 2 (aperture ratio 1:2) in both directions. The field is not given.
- Film plane at the printed intercept length of 43.3.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -101.3 | 4.0 | 1.591 / 61.0 | cylinder X |
| 2 | 50.0 | 7.7 | 1.762 / 27.2 | cylinder X |
| 3 | 87.3 | 71.3 | air | cylinder X |
| 4 | infinity | 4.4 | 1.711 / 30.3 |  |
| 5 | 122.4 | 9.5 | 1.716 / 53.8 | cylinder X |
| 6 | -122.4 | 2.0 | air | cylinder X |
| 7 | 38.4 | 6.0 | 1.681 / 54.9 |  |
| 8 | -783.3 | 0.1 | air |  |
| 9 | 35.9 | 3.8 | 1.758 / 52.3 |  |
| 10 | 55.5 | 2.2 | air |  |
| 11 | -575.3 | 9.2 | 1.624 / 36.4 |  |
| 12 | 18.8 | 6.1 | air | stop, assumed |
| 13 | -18.5 | 1.5 | 1.704 / 30.1 |  |
| 14 | 70.7 | 1.7 | air |  |
| 15 | 99.6 | 4.4 | 1.792 / 47.5 |  |
| 16 | -26.0 | 0.3 | air |  |
| 17 | 115.2 | 3.9 | 1.732 / 54.7 |  |
| 18 | -53.2 | 43.3 | air |  |

Materials are index / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_y | focal length, vertical (YZ) |  | 60.6 | mm | 0.24 | printed | Table I |
| f_x | focal length, horizontal (XZ) |  | 31.5 | mm | 0.13 | printed | Table I |
| ratio | anamorphic factor |  | 1.923 |  | 0.006 | printed | Table I |
| bf_y | paraxial focus from the last surface, vertical |  | 43.3 | mm | 0.2 | printed | intercept length |
| bf_x | paraxial focus from the last surface, horizontal |  | 43.3 | mm | 0.2 | printed | intercept length |

## Printed but not compared

- FIG. 1, field curvature: drawn by hand, and the field is not given.

## Notes

- A second AI compared the numbers with the source and found no mistake.
