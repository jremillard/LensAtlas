# Zoom lens, 14 elements, 3.985 to 90.862 mm, f/1.65 to 3.28

- lens: US9432585B2/embodiment-4
- source: US9432585B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.985 to 90.862
- f_number: 1.65 to 3.28
- half_field_deg: 39.09 to 1.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 7 aspheric surfaces. The focal length is 3.985 to 90.862 mm at f/1.65 to 3.28, with a
half field of 39.09 to 1.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.985 | 1.649 | 39.09 | 0.95 | 54.665 | 14.4 | 4.895 | 1.921 |
| 2 | 19.012 | 2.634 | 9.24 | 33.883 | 21.732 | 4.803 | 8.714 | 7.699 |
| 3 | 90.862 | 3.283 | 1.96 | 52.468 | 3.147 | 3.9 | 8.546 | 8.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.744 | 1.6 | 1.90366 / 31.32 | element 1 |
| 2 | 57 | 9.4 | 1.497 / 81.608 | element 2 |
| 3 | 2760 | 0.15 | air |  |
| 4 | 62.081 | 7.097 | 1.59282 / 68.63 | element 3 |
| 5 | 493.391 | 0.15 | air |  |
| 6 | 69.988 | 3.934 | 1.8042 / 46.503 | element 4 |
| 7 | 157.174 | d7 | air |  |
| 8 | 180.409 | 1.2 | 1.88202 / 37.22 | element 5, asphere |
| 9 | 11.619 | 7.12 | air | asphere |
| 10 | -23 | 0.6 | 1.881 / 40.14 | element 6 |
| 11 | 190.368 | 0.5 | air |  |
| 12 | 63.5 | 3.7 | 1.92286 / 20.88 | element 7, asphere |
| 13 | -23.011 | 0.6 | 1.7725 / 49.624 | element 8 |
| 14 | -217.57 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 14.94 | 2.7 | 1.68893 / 31.161 | element 9, asphere |
| 17 | 33.101 | 5.7 | air | asphere |
| 18 | 32.427 | 0.58 | 1.92119 / 23.96 | element 10 |
| 19 | 15.5 | 1.5 | air |  |
| 20 | 19.835 | 3.8 | 1.4971 / 81.56 | element 11, asphere |
| 21 | -25.921 | 0.7 | 1.71736 / 29.5 | element 12 |
| 22 | -42.671 | d22 | air |  |
| 23 | 23.729 | 4 | 1.4971 / 81.56 | element 13, asphere |
| 24 | -15.297 | 0.6 | 1.58144 / 40.89 | element 14 |
| 25 | -40.633 | d25 | air |  |
| 26 | infinity | 2.345 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air |  |
| 28 | infinity | 17.2 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 2.68992E-05 | -1.78159E-07 | 3.0748E-10 | 0 |
| 9 | 0 | 3.64203E-05 | 1.53703E-07 | 8.80948E-10 | -5.55546E-11 |
| 12 | 0 | 1.58044E-05 | -2.84749E-08 | -1.62768E-09 | 1.0489E-11 |
| 16 | 0 | -2.34188E-05 | 1.72079E-08 | 0 | 0 |
| 17 | 0 | -1.49117E-05 | 1.25473E-07 | 0 | 0 |
| 20 | 0 | -2.8862E-05 | 0 | 0 | 0 |
| 23 | 0 | -2.74631E-06 | -2.65136E-08 | 2.0574E-09 | -2.36304E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.985 | mm | 0.0159 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 19.012 | mm | 0.076 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 90.862 | mm | 0.363 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
