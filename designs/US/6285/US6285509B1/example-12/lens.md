# Projection zoom lens for a liquid crystal projector, 12 elements, 48.508 to 62.24 mm, f/1.8 to 2.2

- lens: US6285509B1/example-12
- source: US6285509B1
- example: Example 12, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 48.508 to 62.24
- f_number: 1.8 to 2.2
- half_field_deg: 13.05 to 10.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a projector with liquid crystal panels, listed from the screen to the
panels. 12 elements (the glass block at the end stands for the prism that joins the three colors), 2
aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 48.50796 | 1.8 | 13.05 | 17.86 | 2.23 | 17.76 | 1.21 | 11.2879 |
| 2 | 54.4 | not given | not given | 10 | 3.8 | 14.48 | 10.77 | 11.2989 |
| 3 | 62.24 | 2.2 | 10.45 | 2.15 | 6.56 | 9.51 | 20.84 | 11.2992 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.479 | 4 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 35.542 | 23.71 | air |  |
| 3 | -151.084 | 3 | 1.51633 / 64.1 | element 2 |
| 4 | 56.459 | 1.77 | air |  |
| 5 | 55.368 | 5.45 | 1.80518 / 25.4 | element 3 |
| 6 | 83.102 | d6 | air |  |
| 7 | 81.106 | 8.31 | 1.78590 / 44.2 | element 4 |
| 8 | -453.504 | 27.49 | air |  |
| 9 | 62.681 | 9.26 | 1.83400 / 37.2 | element 5 |
| 10 | -42.913 | 1.8 | 1.84665 / 23.8 | element 6 |
| 11 | 2155.8 | d11 | air |  |
| 12 | -145.867 | 1.7 | 1.58144 / 40.8 | element 7 |
| 13 | 57.174 | d13 | air |  |
| 14 | -44.352 | 2 | 1.67270 / 32.1 | element 8 |
| 15 | 199.293 | 0.42 | air |  |
| 16 | 270.11 | 9.84 | 1.77250 / 49.6 | element 9 |
| 17 | -51.072 | 5.18 | air |  |
| 18 | -36.882 | 2.6 | 1.68893 / 31.1 | element 10 |
| 19 | -45.325 | 3.64 | air |  |
| 20 | 433.887 | 9.16 | 1.69680 / 55.5 | element 11 |
| 21 | -91.944 | d21 | air |  |
| 22 | 90.765 | 10.49 | 1.49171 / 57.4 | element 12 |
| 23 | -232.974 | 14 | air | asphere |
| 24 | infinity | 45 | 1.51633 / 64.2 | filter or cover plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.50264e-05 | 6.06193E-07 | 7.46606E-11 | 7.71536E-14 | -1.12405E-17 |
| 23 | -0.0128036 | 5.09749E-07 | 5.33821E-10 | -6.16053E-13 | 4.24068E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.50796 | mm | 0.194 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 54.4 | mm | 0.2176 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 62.24 | mm | 0.249 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 11, which also carries the stop, is not printed (only "(Stop)" stands
  there). It was calculated: 2155.8 mm is the one value that gives the printed focal lengths and
  keeps the image in one place at all zoom positions.
- The table of variable distances repeats the focal lengths of example 11 (48.33, 56.32, 62.80). The
  head of example 12 gives 48.50796 to 62.24 mm, and the numbers of the table lead to these. The
  focal length of the middle position (54.38) is calculated.
- The patent does not print the distance of the image. The last thickness is calculated: 11.288,
  11.299, 11.299 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
