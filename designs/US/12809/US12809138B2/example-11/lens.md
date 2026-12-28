# Zoom lens, 11 elements, 14.44 to 29.09 mm, f/4.1 to 6.4

- lens: US12809138B2/example-11
- source: US12809138B2
- example: Numerical Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.44 to 29.09
- f_number: 4.1 to 6.4
- half_field_deg: 43.41 to 25.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus having
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 14.44 to 29.09 mm at
f/4.1 to 6.4, with a half field of 43.41 to 25.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d18 | d20 |
|---|---|---|---|---|---|---|
| 1 | 14.44 | 4.1 | 43.41 | 16.17 | 2.41 | 6.75 |
| 2 | 20.17 | 5.07 | 34.11 | 8.48 | 3.08 | 13.76 |
| 3 | 29.09 | 6.4 | 25.15 | 0.8 | 8.46 | 16.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 620.156 | 1 | 1.8061 / 40.9 | element 1 |
| 2 | 13.951 | 3.2 | air |  |
| 3 | 31.386 | 1.77 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 16.34 | 2.55 | air | asphere |
| 5 | -2188.375 | 1 | 1.43875 / 94.7 | element 3 |
| 6 | 22.775 | 3.74 | 1.90043 / 37.4 | element 4 |
| 7 | -107.41 | 1.34 | air |  |
| 8 | -53.431 | 1 | 1.43875 / 94.7 | element 5 |
| 9 | -351.116 | d9 | air |  |
| 10 | 18.205 | 2.17 | 1.6968 / 55.5 | element 6 |
| 11 | -182.56 | 2.82 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 11.712 | 2.38 | 1.43875 / 94.7 | element 7 |
| 14 | -80.486 | 0.31 | air |  |
| 15 | -25.729 | 2 | 1.60342 / 38 | element 8 |
| 16 | 10.136 | 1.04 | air |  |
| 17 | 20.451 | 2.17 | 1.43875 / 94.7 | element 9 |
| 18 | -17.817 | d18 | air |  |
| 19 | -40.343 | 1.5 | 1.5311 / 55.9 | element 10, asphere |
| 20 | 106.642 | d20 | air | asphere |
| 21 | -547.596 | 5.61 | 1.497 / 81.5 | element 11 |
| 22 | -21.883 | 13.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.92346E-04 | 1.46585E-06 | -5.19278E-09 |
| 4 | 0 | -2.49552E-04 | 1.56459E-06 | -7.02285E-09 |
| 19 | 0 | 2.25885E-04 | -7.11818E-07 | -1.70513E-08 |
| 20 | 0 | 2.8361E-04 | -1.54983E-06 | -2.79368E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.44 | mm | 0.0578 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.1 | mm | 0.0524 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.41 deg, position 1 | 11.46 | mm | 0.229 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 20.17 | mm | 0.0807 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.1 | mm | 0.0524 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 29.09 | mm | 0.116 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.1 | mm | 0.0524 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 13.1618): data match the table; paraxial focus at tele is
  13.16 against the constant printed BF 13.10.
