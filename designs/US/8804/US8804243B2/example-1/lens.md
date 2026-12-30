# Zoom lens, 15 elements, 1 to 12.44 mm, f/1.85 to 3.48

- lens: US8804243B2/example-1
- source: US8804243B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.44
- f_number: 1.85 to 3.48
- half_field_deg: 36.97 to 2.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 12 aspheric surfaces. The focal length is 1 to 12.44 mm at f/1.85 to 3.48, with a half
field of 36.97 to 2.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d21 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 36.97 | 0.224 | 5.518 | 1.726 | 0.695 | 0.252105 |
| 2 | 3.53 | 2.72 | 10.48 | 3.369 | 2.372 | 0.798 | 1.623 | 0.252435 |
| 3 | 12.44 | 3.48 | 2.96 | 5.294 | 0.447 | 1.011 | 1.41 | 0.256622 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.1606 | 0.287 | 2.001 / 29.1 | element 1 |
| 2 | 80.3153 | 0.214 | air |  |
| 3 | -58.9991 | 1.277 | 1.59282 / 68.6 | element 2 |
| 4 | -4.7996 | 0.303 | 1.90366 / 31.3 | element 3 |
| 5 | -33.1179 | 0.8 | 1.72916 / 54.7 | element 4 |
| 6 | -7.2805 | 0.048 | air |  |
| 7 | 7.1434 | 0.872 | 1.85135 / 40.1 | element 5 |
| 8 | -32.0626 | d8 | air | asphere |
| 9 | -38.3212 | 0.208 | 1.88202 / 37.2 | element 6, asphere |
| 10 | 2.0542 | 0.464 | air | asphere |
| 11 | -2.4133 | 0.144 | 1.883 / 40.8 | element 7 |
| 12 | 3.0122 | 0.486 | 1.94595 / 18 | element 8 |
| 13 | -7.9896 | d13 | air |  |
| 14 | infinity | 0.495 | air | stop |
| 15 | 3.6892 | 0.767 | 1.88202 / 37.2 | element 9, asphere |
| 16 | -7.9507 | 0.224 | air | asphere |
| 17 | 4.1823 | 0.744 | 1.48749 / 70.4 | element 10 |
| 18 | -4.0352 | 0.144 | 2.0006 / 25.5 | element 11 |
| 19 | 3.3975 | d19 | air |  |
| 20 | 2.662 | 0.677 | 1.55332 / 71.7 | element 12, asphere |
| 21 | -3.9843 | d21 | air | asphere |
| 22 | -3.4775 | 0.224 | 1.88202 / 37.2 | element 13, asphere |
| 23 | 2.3331 | 0.447 | air | asphere |
| 24 | 2.0237 | 1.455 | 1.5346 / 56.3 | element 14, asphere |
| 25 | -2.0641 | 0.316 | air | asphere |
| 26 | -7.6599 | 0.479 | 1.5346 / 56.3 | element 15 |
| 27 | -2.8741 | 0.435 | air | asphere |
| 28 | infinity | 0.54 | 1.5168 / 64.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 4.84185E-04 | -7.30657E-06 | -1.8996E-07 | 2.46552E-08 |
| 9 | 0 | -1.92177E-02 | 2.8684E-02 | -9.0783E-03 | 0 |
| 10 | 0 | -3.04466E-02 | 2.69806E-02 | 1.80995E-02 | -1.26046E-02 |
| 15 | 0 | -4.98834E-03 | 1.12802E-03 | 0 | 0 |
| 16 | 0 | -2.82963E-03 | 2.20819E-03 | -2.53557E-04 | 1.48778E-05 |
| 20 | 0 | -1.15713E-02 | 8.72308E-03 | 0 | 0 |
| 21 | 0 | 1.01814E-02 | 2.78019E-03 | 4.39223E-03 | -1.43377E-03 |
| 22 | 0 | -4.85768E-02 | 5.52253E-02 | 0 | 0 |
| 23 | 0 | -1.0146E-01 | 7.62273E-02 | -2.34659E-02 | 1.44526E-02 |
| 24 | 0 | -2.42722E-02 | 4.72927E-03 | -1.79768E-03 | 3.04912E-06 |
| 25 | 0 | 5.95776E-02 | -3.33092E-03 | 1.54207E-05 | 1.08795E-04 |
| 27 | 0 | 5.98079E-02 | -5.8583E-03 | 5.7044E-03 | -5.1228E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 3.53 | mm | 0.0141 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.44 | mm | 0.0498 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
