# Camera lens, 14 elements, 18.418 mm, f/3.5

- lens: US4957355A/embodiment-6
- source: US4957355A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.418
- f_number: 3.5
- half_field_deg: 50
- magnification: -0.084
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 14 elements and
one aspheric surface. The focal length is 18.418 mm at f/3.5, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.5 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d18 | d24 |
|---|---|---|---|---|---|---|
| 1 | infinity | 18.418 | 3.5 | 50 | 3.469 | 38.036 |
| 2 | 198.667 | not given | not given | not given | 1.409 | 40.096 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.468 | 1.5 | 1.79668 / 45.4 | element 1 |
| 2 | 25.408 | 4.5 | air |  |
| 3 | 36.586 | 7 | 1.6516 / 58.5 | element 2 |
| 4 | 307.778 | 0.1 | air |  |
| 5 | 21.467 | 1 | 1.79668 / 45.4 | element 3 |
| 6 | 13.177 | 3.9 | air |  |
| 7 | 26.377 | 1 | 1.62041 / 60.1 | element 4 |
| 8 | 13.648 | 2.5 | air |  |
| 9 | 39.31 | 1 | 1.62041 / 60.1 | element 5 |
| 10 | 10.376 | 4.5 | 1.59507 / 35.5 | element 6 |
| 11 | 13.044 | 1.2 | air |  |
| 12 | 28.874 | 11 | 1.69911 / 27.8 | element 7 |
| 13 | -21.448 | 2.35 | air |  |
| 14 | -26.846 | 4.5 | 1.64831 / 33.7 | element 8 |
| 15 | -14.715 | 1.2 | 1.86074 / 23 | element 9 |
| 16 | 94.602 | 0.4 | air |  |
| 17 | 77.278 | 3.4 | 1.66755 / 42 | element 10 |
| 18 | -14.604 | d18 | air |  |
| 19 | -23.607 | 1.48 | 1.50137 / 56.4 | element 11 |
| 20 | -26.397 | 0.02 | 1.49712 / 55.9 | element 12, asphere |
| 21 | -26.397 | 0.7 | air | asphere |
| 22 | -27.534 | 5.3 | 1.59319 / 67.9 | element 13 |
| 23 | -12.276 | 1.4 | 1.86074 / 23 | element 14 |
| 24 | -15.246 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 5.877E-05 | 2.207E-07 | -1.418E-09 | 5.051E-12 |
| 21 | 0 | 5.877E-05 | 2.207E-07 | -1.418E-09 | 5.051E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.418 | mm | 0.0737 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial image distance from the last surface | position 1 | 38.036 | mm | 0.152 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial image distance from the last surface | position 2 | 40.096 | mm | 0.16 | printed | lens table of Embodiment 6 in text.md |
| magnification_2 | magnification | position 2 | -0.084 |  | 0.002 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and field: The text gives a brightness of F/3.5 and an angle of view of 100 degrees for
  this embodiment.
- Object distance at position 2: calculated from the printed magnification. The patent calls this
  setting R = 300, the distance from the object to the image in mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.