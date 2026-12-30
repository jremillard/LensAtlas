# Zoom lens, 6 elements, 36.2 to 80 mm, f/3.5 to 6.2

- lens: US5424870A/embodiment-10
- source: US5424870A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 80
- f_number: 3.5 to 6.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 6
elements and 10 aspheric surfaces. The focal length is 36.2 to 80 mm at f/3.5 to 6.2. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.5 | not given | 3 | 15.139 | 7.540908 |
| 2 | 55 | 4.7 | not given | 12.664 | 6.921 | 23.458994 |
| 3 | 80 | 6.2 | not given | 18.878 | 1.111 | 44.266243 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.27 | 1.5 | 1.70055 / 30.11 | element 1, asphere |
| 2 | 26.662 | 1 | air | asphere |
| 3 | 18.587 | 3.2 | 1.54072 / 47.2 | element 2, asphere |
| 4 | 58.025 | d4 | air | asphere |
| 5 | -19.231 | 1.5 | 1.5927 / 35.45 | element 3, asphere |
| 6 | 79.948 | 1 | air | asphere |
| 7 | 97.895 | 3 | 1.67 / 57.07 | element 4, asphere |
| 8 | -12.64 | 0 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -38.47 | 2.699 | 1.72342 / 37.88 | element 5, asphere |
| 11 | -28.392 | 4.5 | air |  |
| 12 | -10.844 | 1.799 | 1.67 / 57.07 | element 6, asphere |
| 13 | -29.947 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.00067 | -5.1336E-05 | 3.044E-07 | -6.2567E-10 |
| 2 | -0.00258 | 2.2781E-05 | -3.636E-07 | -2.5279E-10 |
| 3 | -0.08973 | 1.782E-04 | -4.8382E-07 | 7.7747E-09 |
| 4 | -0.0027 | 1.0355E-04 | 6.1129E-07 | 5.8086E-09 |
| 5 | -0.06432 | -4.1401E-04 | 2.0299E-06 | 7.0886E-09 |
| 6 | -0.0031 | -1.998E-04 | 7.7001E-07 | 1.0354E-08 |
| 7 | -0.00764 | 1.0725E-04 | -1.2034E-06 | 5.7116E-09 |
| 8 | -0.20286 | 2.8962E-05 | 1.3373E-06 | -1.1107E-08 |
| 10 | 1.0557 | 4.1796E-05 | -4.234E-09 | 1.7777E-09 |
| 12 | -0.19453 | 1.8239E-05 | -1.0555E-07 | 3.9118E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 11 is printed as -328.392 and taken as -28.392. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
