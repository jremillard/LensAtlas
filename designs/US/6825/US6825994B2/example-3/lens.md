# Telephoto lens, 14 elements, 180 mm, f/3.6

- lens: US6825994B2/example-3
- source: US6825994B2
- example: Example 3, in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 180
- f_number: 3.6
- half_field_deg: 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Photographic optical system". It has 14
elements with spherical surfaces only. The focal length is 180 mm at f/3.6, with a half field of
6.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d12 | d17 | d18 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 180 | 3.6 | 6.85 | 2.71 | 18.99 | 17.49 | 33.11 | 67.705351 |
| 2 | 244.381 | not given | not given | not given | 20.06 | 1.64 | 1.5 | 49.11 | 67.712236 |
| 3 | 245.164 | not given | not given | not given | 20.06 | 1.64 | 1.5 | 46.83 | 67.704905 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.806 | 4.75 | 1.48749 / 70.2 | element 1 |
| 2 | -167.403 | 0.2 | air |  |
| 3 | 96.493 | 7.61 | 1.497 / 81.5 | element 2 |
| 4 | -115.166 | 2.15 | air |  |
| 5 | -97.473 | 2.7 | 1.801 / 35 | element 3 |
| 6 | -2344.029 | 0.2 | air |  |
| 7 | 77.432 | 3.43 | 1.497 / 81.5 | element 4 |
| 8 | 188.682 | 4.6 | air |  |
| 9 | 51.519 | 2.9 | 1.80518 / 25.4 | element 5 |
| 10 | 39.733 | 1.17 | air |  |
| 11 | 50.039 | 6.08 | 1.48749 / 70.2 | element 6 |
| 12 | -190.512 | d12 | air |  |
| 13 | -230.154 | 1.8 | 1.883 / 40.8 | element 7 |
| 14 | 36.736 | 5.18 | air |  |
| 15 | -80.91 | 1.6 | 1.48749 / 70.2 | element 8 |
| 16 | 38.024 | 4.96 | 1.84666 / 23.9 | element 9 |
| 17 | 460.489 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 34.71 | 6.5 | 1.762 / 40.1 | element 10 |
| 20 | infinity | 0.15 | air |  |
| 21 | 98.551 | 6.5 | 1.497 / 81.5 | element 11 |
| 22 | -46.38 | 2 | 1.5927 / 35.3 | element 12 |
| 23 | 23.152 | d23 | air |  |
| 24 | infinity | 11.36 | air |  |
| 25 | -29.447 | 3 | 1.834 / 37.2 | element 13 |
| 26 | -39.203 | 0.15 | air |  |
| 27 | 120.767 | 6.5 | 1.48749 / 70.2 | element 14 |
| 28 | -58.015 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | lens table of Example 3 in text.md |
| magnification_2 | magnification | position 2 | -1 |  | 0.004 | printed | lens table of Example 3 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.03 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2: life size, focused with the second and third lens groups. Object distance calculated
  from the magnification. Position 3: focused with the fourth group; object distance calculated so
  that the image stays in its place.
- The patent prints a full field of 15.4 to 13.7 degrees. 13.7 belongs to far objects: it gives the
  image height 21.6 with the focal length 180. 15.4 gives the same height with the focal length of
  position 3, 160.0.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.