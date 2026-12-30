# Zoom lens, 13 elements, 29.098 to 175.502 mm, f/4.33 to 13.95

- lens: US6342972B1/example-4
- source: US6342972B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.098 to 175.502
- f_number: 4.33 to 13.95
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 13
elements and 8 aspheric surfaces. The focal length is 29.098 to 175.502 mm at f/4.33 to 13.95. The
table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 29.098 | 4.332 | not given | 2 | 2.6224 | 7.4849 | 7.798054 |
| 2 | 63.89 | 6.291 | not given | 9.74 | 1.0617 | 4.409 | 22.978635 |
| 3 | 175.502 | 13.947 | not given | 12.3486 | 0.77 | 2.2023 | 78.101232 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -54.7483 | 1.55 | 1.456 / 90.33 | element 1 |
| 2 | -25.382 | 0.1 | air | asphere |
| 3 | -27.9942 | 0.65 | 1.801 / 34.97 | element 2 |
| 4 | 737.0046 | 1.55 | 1.57099 / 50.8 | element 3 |
| 5 | -58.8812 | 0.1 | air |  |
| 6 | 13.6043 | 2.4847 | 1.51823 / 58.9 | element 4, asphere |
| 7 | 89.7212 | d7 | air |  |
| 8 | -38.984 | 1 | 1.788 / 47.37 | element 5 |
| 9 | 8.5653 | 0.4116 | air |  |
| 10 | 9.7826 | 1.6941 | 1.80518 / 25.42 | element 6, asphere |
| 11 | 36.5623 | 1.4008 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 15.095 | 1 | 1.6668 / 33.05 | element 7, asphere |
| 14 | 19.6307 | 0.3933 | air |  |
| 15 | 15.7981 | 3.25 | 1.497 / 81.54 | element 8 |
| 16 | -7.4752 | 0.1 | air | asphere |
| 17 | -11.8415 | 1 | 1.801 / 34.97 | element 9 |
| 18 | 26.8643 | 3.2754 | 1.53996 / 59.46 | element 10 |
| 19 | -8.6669 | d19 | air | asphere |
| 20 | -8.5087 | 1 | 1.788 / 47.37 | element 11, asphere |
| 21 | -22.9097 | 3.6156 | 1.84666 / 23.78 | element 12 |
| 22 | -10.2703 | 0.7869 | air |  |
| 23 | -9.7278 | 1.2 | 1.788 / 47.37 | element 13, asphere |
| 24 | 149.5326 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 6.5267E-06 | -5.999E-09 | -7.064E-10 | 7.4473E-12 |
| 6 | 0 | -5.3474E-06 | -4.8261E-09 | -1.718E-09 | 1.3001E-11 |
| 10 | 0 | 6.7086E-05 | -3.494E-06 | 2.0284E-07 | -5.8999E-09 |
| 13 | 0 | -2.9921E-04 | -1.6271E-06 | -2.6192E-07 | -1.0094E-09 |
| 16 | 0 | 3.8418E-04 | -8.7877E-07 | -2.5688E-07 | 4.5783E-09 |
| 19 | 0 | 6.5781E-05 | 1.6308E-07 | 3.3452E-08 | -5.3648E-10 |
| 20 | 0 | 4.4479E-04 | -1.209E-06 | -5.4574E-12 | -9.2936E-11 |
| 23 | 0 | -1.1586E-04 | 7.7442E-07 | -6.212E-09 | 1.9423E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.098 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.799 | mm | 0.0312 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 63.89 | mm | 0.256 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.982 | mm | 0.0919 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 175.502 | mm | 0.702 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.118 | mm | 0.312 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A8 of surface 23 is printed as "-6.2120 x -9", without the 10. It is read as -6.2120e-9.
