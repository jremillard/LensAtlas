# Zoom lens, 11 elements, 5.853 to 17.56 mm, f/3.21 to 5.1

- lens: US7532408B2/example-2
- source: US7532408B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.853 to 17.56
- f_number: 3.21 to 5.1
- half_field_deg: 32.94 to 11.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable magnification optical system and
image-taking apparatus". It has 11 elements and 4 aspheric surfaces. The focal length is 5.853 to
17.56 mm at f/3.21 to 5.1, with a half field of 32.94 to 11.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.853 | 3.211 | 32.941 | 7.187 | 0.618 | 7.549 | 2.209 | 1.742 | 0.504433 |
| 2 | 9.892 | 3.954 | 20.2005 | 4.121 | 3.684 | 4.484 | 1.603 | 5.413 | 0.507515 |
| 3 | 17.56 | 5.1 | 11.618 | 0.554 | 7.251 | 0.917 | 2.516 | 8.067 | 0.504152 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.658 | 0.7 | 1.7725 / 49.36 | element 1 |
| 2 | 6.475 | 2.422 | air | asphere |
| 3 | infinity | 6.5 | 1.84666 / 23.78 |  |
| 4 | infinity | d4 | air |  |
| 5 | infinity | 1.01 | 1.58913 / 61.24 | element 2 |
| 6 | -20.965 | 0.1 | air |  |
| 7 | 11.576 | 1.676 | 1.7859 / 43.93 | element 3 |
| 8 | -22.204 | 0.6 | 1.84666 / 23.78 | element 4 |
| 9 | -162.342 | d9 | air |  |
| 10 | -19.565 | 1.199 | 1.84666 / 23.78 | element 5 |
| 11 | -5.268 | 0.6 | 1.883 / 40.8 | element 6 |
| 12 | 18.45 | 0.402 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 22.468 | 2 | 1.58913 / 61.24 | element 7 |
| 15 | -10.66 | 0.1 | air |  |
| 16 | 12.349 | 2.581 | 1.497 / 81.61 | element 8 |
| 17 | -8.786 | 0.6 | 1.84666 / 23.78 | element 9 |
| 18 | -33.96 | d18 | air |  |
| 19 | -22.681 | 0.85 | 1.6028 / 28.3 | element 10, asphere |
| 20 | 11.213 | d20 | air | asphere |
| 21 | 8.692 | 1.986 | 1.6028 / 28.3 | element 11, asphere |
| 22 | 53.704 | 5.768 | air |  |
| 23 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.42823E-04 | -1.01728E-05 | 2.39218E-07 | -9.02508E-09 |
| 19 | 0 | -7.06319E-05 | 2.69369E-06 | -2.29866E-07 | 0 |
| 20 | 0 | -4.70796E-05 | 2.01628E-06 | -3.85764E-07 | 0 |
| 21 | 0 | -1.18709E-04 | 9.4972E-07 | -4.80307E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.853 | mm | 0.0234 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.892 | mm | 0.0396 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.56 | mm | 0.0702 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
