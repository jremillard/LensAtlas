# Zoom lens, 9 elements, 2.22 to 14.49 mm, f/10.1 to 12.83

- lens: US10012823B2/table-4
- source: US10012823B2
- example: TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.22 to 14.49
- f_number: 10.1 to 12.83
- half_field_deg: 45.3 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 9 elements and 4 aspheric surfaces. The focal length is 2.22 to 14.49 mm
at f/10.1 to 12.83, with a half field of 45.3 to 6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 2.22 | 10.1 | 45.3 | 0.23 | 19.47 | 1 | 2.18164 |
| 2 | 8.9 | 36.78 | 10.1 | 11.35 | 3.79 | 5.56 | 2.18473 |
| 3 | 14.49 | 12.83 | 6.2 | 9.6 | 0.98 | 10.12 | 2.18717 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.292 | 1.5 | 1.48749 / 70.2 | element 1 |
| 2 | -88.629 | d2 | air |  |
| 3 | 28.4 | 0.4 | 1.85135 / 40.1 | element 2, asphere |
| 4 | 7.009 | 2.7 | air | asphere |
| 5 | -8.979 | 0.4 | 1.59522 / 67.7 | element 3 |
| 6 | 17.094 | 0.15 | air |  |
| 7 | 11.95 | 0.95 | 1.95906 / 17.5 | element 4 |
| 8 | 29.969 | d8 | air |  |
| 9 | infinity | -0.35 | air | stop |
| 10 | 4.467 | 2.2 | 1.55332 / 71.7 | element 5, asphere |
| 11 | -18.525 | 0.15 | air | asphere |
| 12 | 6.786 | 1.4 | 1.90043 / 37.4 | element 6 |
| 13 | -30.931 | 0.4 | 1.85478 / 24.8 | element 7 |
| 14 | 3.216 | 1.1 | air |  |
| 15 | 5.792 | 0.4 | 1.49700 / 81.5 | element 8 |
| 16 | 3.993 | 0.25 | air |  |
| 17 | 4.305 | 1.45 | 1.58144 / 40.8 | element 9 |
| 18 | -111.628 | d18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.1 | prism, filter or cover glass |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -9.02943E-04 | 7.14054E-05 | -1.22365E-06 | 0 | 0 |
| 4 | 0 | -7.59752E-04 | 8.19542E-05 | -4.1158E-07 | 1.34611E-07 | 0 |
| 10 | 0 | -1.15131E-03 | -8.43653E-05 | 7.80854E-06 | -8.08848E-07 | 2.83415E-08 |
| 11 | 0 | 7.10733E-04 | -5.80347E-05 | 6.64499E-06 | -4.86651E-07 | 2.23404E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.22 | mm | 0.00993 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.3 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.9 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.1 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 14.49 | mm | 0.058 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.2 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
