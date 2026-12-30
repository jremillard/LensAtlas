# Zoom lens, 7 elements, 18.65 to 53.36 mm, f/3.49 to 5.88

- lens: US7869135B2/example-2
- source: US7869135B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.65 to 53.36
- f_number: 3.49 to 5.88
- half_field_deg: 36.2 to 14.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and one aspheric surface. The focal length is 18.65 to 53.36 mm at
f/3.49 to 5.88, with a half field of 36.2 to 14.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d16 |
|---|---|---|---|---|---|---|
| 1 | 18.65 | 3.49 | 36.2 | 35.92 | 0 | 35.303975 |
| 2 | 32.71 | 4.44 | 22.65 | 12.97 | 5.35 | 43.541386 |
| 3 | 53.36 | 5.88 | 14.35 | 1.2 | 13.2 | 55.638279 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.86 | 1.5 | 1.696797 / 55.5 | element 1 |
| 2 | 17.34 | 6.52 | air |  |
| 3 | 90.507 | 1.2 | 1.58 / 49 | element 2 |
| 4 | 15.693 | 5.6 | air | asphere |
| 5 | 23.402 | 3.2 | 1.755199 / 27.5 | element 3 |
| 6 | 46.615 | d6 | air |  |
| 7 | 26.177 | 2.3 | 1.570989 / 50.8 | element 4 |
| 8 | 1173.627 | 1.09 | air |  |
| 9 | infinity | 2.5 | air | stop |
| 10 | 22.003 | 3.6 | 1.570989 / 50.8 | element 5 |
| 11 | -50.055 | 0.27 | air |  |
| 12 | -33.363 | 8.46 | 1.740769 / 27.8 | element 6 |
| 13 | 17.878 | 0.68 | air |  |
| 14 | 43.918 | 2.7 | 1.581439 / 40.8 | element 7 |
| 15 | -25.006 | d15 | air |  |
| 16 | infinity | d16 | air | flare stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.00487E-05 | -8.64259E-08 | 1.23905E-10 | -2.38767E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.65 | mm | 0.0746 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 32.71 | mm | 0.131 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 53.36 | mm | 0.213 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
