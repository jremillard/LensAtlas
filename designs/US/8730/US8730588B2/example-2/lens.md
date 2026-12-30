# Zoom lens, 16 elements, 18.55 to 130.88 mm, f/3.61 to 5.77

- lens: US8730588B2/example-2
- source: US8730588B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.55 to 130.88
- f_number: 3.61 to 5.77
- half_field_deg: 38.95 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup unit". It has 16
elements and 2 aspheric surfaces. The focal length is 18.55 to 130.88 mm at f/3.61 to 5.77, with a
half field of 38.95 to 6.1 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 18.55 | 3.61 | 38.95 | 2.02 | 21.83 | 8 | 39.734065 |
| 2 | 50 | 4.43 | 15.5 | 24.48 | 9.26 | 3.15 | 60.584105 |
| 3 | 130.88 | 5.77 | 6.1 | 42.45 | 1.4 | 1 | 84.767426 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 231.944 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 74.914 | 7 | 1.72916 / 54.67 | element 2 |
| 3 | -336.238 | 0.1 | air |  |
| 4 | 50.581 | 4 | 1.7725 / 49.62 | element 3 |
| 5 | 90.934 | d5 | air |  |
| 6 | 82.549 | 0.15 | 1.5342 / 41.73 | element 4, asphere |
| 7 | 61.894 | 0.9 | 1.83481 / 42.72 | element 5 |
| 8 | 14.469 | 6.59 | air |  |
| 9 | -29.098 | 0.9 | 1.7725 / 49.62 | element 6 |
| 10 | 47.579 | 0.13 | air |  |
| 11 | 34.238 | 4.9 | 1.84666 / 23.78 | element 7 |
| 12 | -34.238 | 1.52 | air |  |
| 13 | -20.322 | 0.9 | 1.7725 / 49.62 | element 8 |
| 14 | -67.571 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 26.805 | 0.9 | 1.83481 / 42.72 | element 9 |
| 17 | 17.324 | 4.55 | 1.56883 / 56.04 | element 10 |
| 18 | -58.043 | 0.97 | air |  |
| 19 | -25.354 | 0.9 | 1.834 / 37.34 | element 11 |
| 20 | -44.571 | d20 | air |  |
| 21 | 20.757 | 6.96 | 1.497 / 81.61 | element 12 |
| 22 | -38.65 | 1.3 | air |  |
| 23 | 43.045 | 0.15 | 1.5342 / 41.73 | element 13, asphere |
| 24 | 81.914 | 0.9 | 1.834 / 37.34 | element 14 |
| 25 | 22.942 | 3.64 | air |  |
| 26 | 167.578 | 1.96 | 1.51742 / 52.15 | element 15 |
| 27 | 28.587 | 5.32 | 1.497 / 81.61 | element 16 |
| 28 | -55.422 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.65 | 1.39E-05 | -1.777E-08 | 3.77E-11 | 1.991E-13 | 0 |
| 23 | -2.58 | -3.908E-05 | -5.932E-08 | -1.096E-09 | 1.064E-11 | -4.813E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.55 | mm | 0.0742 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 130.88 | mm | 0.524 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last term of the aspheric table (E, power 12) stands alone in its row. It belongs to surface
  23: only there it makes the picture sharp.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
