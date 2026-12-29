# Zoom lens, 11 elements, 5.1 to 29.5 mm, f/2.1 to 2.88

- lens: US6101043A/example-7
- source: US6101043A
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 29.5
- f_number: 2.1 to 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 6
aspheric surfaces. The focal length is 5.1 to 29.5 mm at f/2.1 to 2.88. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.1 | not given | 0.5 | 13.405 | 4.485 | 1.669 | 2.555854 |
| 2 | 12 | 2.44 | not given | 7.841 | 6.064 | 2.327 | 3.827 | 2.561656 |
| 3 | 29.5 | 2.88 | not given | 13.405 | 0.5 | 0.2 | 5.954 | 2.574852 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.305 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 23.626 | 3.907 | 1.70986 / 53.21 | element 2 |
| 3 | -111.097 | 0.1 | air |  |
| 4 | 16.699 | 1.803 | 1.71897 / 52.85 | element 3 |
| 5 | 26.234 | d5 | air |  |
| 6 | 23.84 | 0.65 | 1.7725 / 49.77 | element 4 |
| 7 | 6.746 | 4.365 | air |  |
| 8 | -7.561 | 0.7 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 13.086 | 1.508 | 1.84666 / 23.82 | element 6 |
| 10 | -23.505 | d10 | air | asphere |
| 11 | infinity | 0.5 | air | stop |
| 12 | 14.624 | 1.699 | 1.7545 / 51.57 | element 7, asphere |
| 13 | -33.093 | 0.6 | 1.84666 / 23.82 | element 8 |
| 14 | 63.509 | d14 | air | asphere |
| 15 | 6.186 | 4.237 | 1.6735 / 48.38 | element 9 |
| 16 | -20.662 | 0.116 | air |  |
| 17 | -55.968 | 1 | 1.84666 / 23.82 | element 10, asphere |
| 18 | 8.991 | 1.261 | air | asphere |
| 19 | 11.736 | 1.326 | 1.48749 / 70.44 | element 11 |
| 20 | 46.541 | d20 | air |  |
| 21 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 6.6406E-04 | -2.2116E-05 | 6.3051E-07 | 0 |
| 10 | 0 | 3.0803E-04 | -8.7997E-06 | -1.9583E-07 | 1.96E-08 |
| 12 | 0 | -1.6926E-04 | 1.2252E-05 | -1.3532E-06 | 4.6314E-08 |
| 14 | 0 | -1.1449E-04 | 1.1354E-05 | -1.1571E-06 | 3.7393E-08 |
| 17 | 0 | 4.3509E-04 | -4.301E-05 | 2.2007E-07 | 0 |
| 18 | 0 | 2.1202E-03 | -6.4354E-07 | 3.1309E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 29.5 | mm | 0.118 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
