# Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.66 to 4.42

- lens: US6483648B1/example-4
- source: US6483648B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 140.5
- f_number: 3.66 to 4.42
- half_field_deg: 37.05 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 14.36 to 140.5 mm at f/3.66 to 4.42, with a half field of
37.05 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.36 | 3.66 | 37.05 | 1.2 | 23.4 | 1.673 | 22.806 | 33.714294 |
| 2 | 45.5 | 3.921 | 12.45 | 21.143 | 8.33 | 11.054 | 15.264 | 45.950371 |
| 3 | 140.5 | 4.423 | 4.1 | 33.231 | 1.122 | 38.777 | 1.9 | 44.78691 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.152 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 45.882 | 8.6 | 1.60311 / 60.64 | element 2 |
| 3 | -419.179 | 0.1 | air |  |
| 4 | 38.411 | 5 | 1.497 / 81.54 | element 3 |
| 5 | 158.939 | d5 | air |  |
| 6 | -2307.27 | 0.85 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 17.969 | 5.912 | air |  |
| 8 | -27.885 | 0.8 | 1.762 / 40.1 | element 5, asphere |
| 9 | 26.513 | 0.222 | air |  |
| 10 | 28.519 | 5.678 | 1.84666 / 23.78 | element 6 |
| 11 | -14.662 | 0.85 | 1.801 / 34.97 | element 7 |
| 12 | 78.835 | d12 | air |  |
| 13 | infinity | 0.85 | air | stop |
| 14 | 20.371 | 3.75 | 1.48749 / 70.23 | element 8, asphere |
| 15 | -31.03 | d15 | air |  |
| 16 | -50.5 | 0.85 | 1.7859 / 44.2 | element 9 |
| 17 | 181.728 | d17 | air |  |
| 18 | 38.678 | 6.128 | 1.497 / 81.54 | element 10 |
| 19 | -26.037 | 0.7 | 1.80518 / 25.42 | element 11 |
| 20 | -66.745 | 0.145 | air |  |
| 21 | 41.819 | 4.045 | 1.60311 / 60.64 | element 12, asphere |
| 22 | -457.095 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.0699E-05 | -4.1251E-09 | 1.1112E-10 | 0 |
| 8 | 0 | -2.8114E-05 | -1.2893E-07 | -2.8298E-10 | 9.1108E-12 |
| 14 | 0 | -2.5544E-05 | -5.1169E-08 | 4.6979E-10 | -4.1023E-12 |
| 21 | 0 | 1.2216E-05 | -2.1992E-09 | 1.2702E-10 | 1.8308E-14 |
| 22 | 0 | 2.4188E-05 | -4.612E-09 | 1.4094E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 33.715 | mm | 0.135 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 45.5 | mm | 0.182 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.952 | mm | 0.184 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 140.5 | mm | 0.562 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.789 | mm | 0.179 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
