# Zoom lens, 9 elements, 4.797 to 23.96 mm, f/2.84 to 5.99

- lens: US8472124B2/example-1
- source: US8472124B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.797 to 23.96
- f_number: 2.84 to 5.99
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 9 elements and 9 aspheric surfaces. The focal length
is 4.797 to 23.96 mm at f/2.84 to 5.99. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7972 | 2.8406 | not given | 0.4 | 6.76865 | 2.21851 | 2.89658 |
| 2 | 10.6206 | 4.0036 | not given | 5.23243 | 3.42643 | 7.5641 | 1.19735 |
| 3 | 23.9603 | 5.9893 | not given | 8.73914 | 0.7 | 13.77992 | 1.48626 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.5174 | 0.1 | 1.63387 / 23.38 | element 1, asphere |
| 2 | 11.6731 | 2.8 | 1.53071 / 55.69 | element 2, asphere |
| 3 | -59.763 | d3 | air | asphere |
| 4 | -53.5764 | 0.7 | 1.883 / 40.76 | element 3 |
| 5 | 5.2689 | 1.5 | air |  |
| 6 | -28.7623 | 1 | 1.63387 / 23.38 | element 4, asphere |
| 7 | -4.9078 | 0.8 | 1.53071 / 55.69 | element 5, asphere |
| 8 | -489.0342 | d8 | air | asphere |
| 9 | infinity | -0.3 | air | stop |
| 10 | 3.9451 | 1.8 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -9.2478 | 0.1 | air | asphere |
| 12 | 4.493 | 1 | 1.6968 / 55.53 | element 7 |
| 13 | 6.5183 | 0.3 | 1.8081 / 22.76 | element 8 |
| 14 | 2.5334 | d14 | air |  |
| 15 | -135.7808 | 1.5 | 1.53071 / 55.69 | element 9 |
| 16 | -11.5417 | d16 | air | asphere |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5524 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.6858E-05 | -1.2805E-06 | 1.1979E-08 | 0 |
| 2 | 0 | 1.3749E-06 | 3.2489E-06 | -7.1847E-08 | 0 |
| 3 | 0 | 7.4235E-05 | -2.1677E-06 | 3.405E-08 | 0 |
| 6 | 38.5355 | -1.8042E-03 | -1.9061E-05 | 8.6783E-06 | -3.159E-07 |
| 7 | 0 | -1.9444E-04 | 1.175E-04 | -9.3665E-06 | 0 |
| 8 | 0 | -2.579E-03 | 2.1105E-06 | 1.1436E-05 | -4.3871E-07 |
| 10 | -0.1243 | -2.4649E-03 | -3.4466E-05 | -8.8522E-06 | -1.2402E-06 |
| 11 | -6.1126 | 5.4821E-06 | -4.5069E-05 | -1.2007E-05 | 0 |
| 16 | 0 | 1.1529E-03 | -8.4167E-05 | 1.5496E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7972 | mm | 0.0192 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.6206 | mm | 0.0425 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 23.9603 | mm | 0.0958 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
