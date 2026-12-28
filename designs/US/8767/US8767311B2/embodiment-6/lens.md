# Zoom lens, 7 elements, 3.54 to 9.71 mm, f/3.07 to 6.22

- lens: US8767311B2/embodiment-6
- source: US8767311B2
- example: Numerical Embodiment 6, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.54 to 9.71
- f_number: 3.07 to 6.22
- half_field_deg: 39.81 to 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system and image pickup device having
the same". It has 7 elements and 8 aspheric surfaces. The focal length is 3.54 to 9.71 mm at f/3.07
to 6.22, with a half field of 39.81 to 16.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.54 | 3.07 | 39.815 | 5.56 | 1.13 | 1.7 | 0.05 |
| 2 | 5.57 | 4.31 | 28.16 | 3.59 | 2.33 | 0.75 | 1.76 |
| 3 | 9.71 | 6.22 | 16.805 | 0.45 | 3.88 | 0.46 | 3.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 11.672 | 0.6 | 1.864 / 40.58 | element 1, asphere |
| 3 | 4.093 | 2.24 | air | asphere |
| 4 | infinity | 5.9 | 1.883 / 40.76 |  |
| 5 | infinity | 0.05 | air |  |
| 6 | 3.765 | 0.8 | 2.0027 / 19.32 | element 2 |
| 7 | 3.577 | d7 | air |  |
| 8 | 3.612 | 1.18 | 1.497 / 81.54 | element 3, asphere |
| 9 | -9.683 | 0.15 | air | asphere |
| 10 | infinity | 0.2 | air | stop |
| 11 | 9.866 | 1 | 1.72916 / 54.68 | element 4 |
| 12 | -8.746 | 1 | 1.5927 / 35.31 | element 5 |
| 13 | 3.204 | d13 | air |  |
| 14 | 48.597 | 1.2 | 1.497 / 81.54 | element 6, asphere |
| 15 | -3.485 | d15 | air | asphere |
| 16 | -3.953 | 0.45 | 1.864 / 40.58 | element 7, asphere |
| 17 | -25.575 | d17 | air | asphere |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 6.88505E-04 | 0 | 0 |
| 3 | 0 | 2.08932E-04 | 7.85502E-05 | -1.17154E-06 |
| 8 | 0 | -1.6783E-03 | 3.79238E-04 | 0 |
| 9 | 0 | 3.44945E-03 | 5.80105E-04 | 0 |
| 14 | 0 | -3.89612E-03 | -1.332E-03 | 0 |
| 15 | 0 | 1E-03 | -1.15519E-03 | 0 |
| 16 | 0 | -9.62673E-03 | -9.50932E-05 | 4.952E-05 |
| 17 | 0 | -1.09946E-04 | 0 | 7.53191E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.54 | mm | 0.0142 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.815 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 5.57 | mm | 0.0223 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 9.71 | mm | 0.0388 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- A8 of surfaces 16 and 17 is printed with impossible exponents (4.95200E+05, 7.53191E+06); it is
  read as E-05 and E-06. The image height in the wide-angle position (about 3.5) does not agree with
  the printed 2.9.
- **Doubtful value** `ih_1` (calculated 3.49343): printed image height 2.9; the printed aspheric
  coefficients are faulty and do not reproduce it.
