# Zoom lens, 7 elements, 6.6 to 31 mm, f/3.91 to 6.28

- lens: US7576927B2/example-9
- source: US7576927B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 31
- f_number: 3.91 to 6.28
- half_field_deg: 31.49 to 7.005
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.6 to 31 mm
at f/3.91 to 6.28, with a half field of 31.49 to 7.005 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.6 | 3.91 | 31.49 | 1 | 15.04 | 2.67 | 4.86 |
| 2 | 14.15 | 4.49 | 14.75 | 6.17 | 7.53 | 8.2 | 5.7 |
| 3 | 31 | 6.28 | 7.005 | 12.38 | 1.08 | 13.56 | 7.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.17 | 2.87 | 1.456 / 90.28 | element 1, asphere |
| 2 | -34.619 | d2 | air | asphere |
| 3 | -17.761 | 0.8 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 6.479 | 1.4 | air | asphere |
| 5 | 11.066 | 1.64 | 1.92286 / 20.88 | element 3 |
| 6 | 30.143 | d6 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 5.96 | 1.81 | 1.64171 / 39.83 | element 4, asphere |
| 9 | -34.259 | 0.12 | air | asphere |
| 10 | 7.643 | 1.9 | 1.72916 / 52.85 | element 5 |
| 11 | -43.828 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 3.808 | d12 | air |  |
| 13 | 24.046 | 2.5 | 1.70154 / 41.24 | element 7 |
| 14 | -19.323 | d14 | air |  |
| 15 | infinity | 0.81 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.57 | air |  |
| 17 | infinity | 0.47 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.98592E-05 | 1.10983E-06 | -1.38799E-08 | 2.05789E-10 |
| 2 | 0 | -2.26413E-05 | 2.33915E-06 | -5.12737E-08 | 6.21743E-10 |
| 3 | 0 | 2.30269E-04 | -1.47119E-06 | -3.88247E-08 | 1.20634E-09 |
| 4 | 0 | -3.23017E-04 | 9.43027E-06 | -8.09017E-07 | 1.22215E-08 |
| 8 | 0 | -1.7049E-04 | -5.22036E-05 | 1.35092E-05 | -1.17412E-06 |
| 9 | 0 | 5.22759E-04 | -5.11852E-05 | 1.21991E-05 | -9.50685E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 14.15 | mm | 0.0566 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 31 | mm | 0.124 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
