# Zoom lens, 7 elements, 4.515 to 12.888 mm, f/2.59 to 4.5

- lens: US6538824B1/example-6
- source: US6538824B1
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.515 to 12.888
- f_number: 2.59 to 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
7 elements and 3 aspheric surfaces. The focal length is 4.515 to 12.888 mm at f/2.59 to 4.5. The
table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.51498 | 2.5879 | not given | 12.82458 | 1.66703 | 0.84088 | 1.208851 |
| 2 | 8.60896 | 3.5446 | not given | 5.03634 | 7.338 | 0.59964 | 1.200038 |
| 3 | 12.88808 | 4.5 | not given | 2 | 12.75814 | 0.58685 | 1.194747 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 1.5565 | 1.6935 / 53.21 | element 1 |
| 2 | infinity | 0.2 | air | asphere |
| 3 | 82.5564 | 0.8 | 1.7432 / 49.34 | element 2 |
| 4 | 5.1873 | 1.4942 | air |  |
| 5 | 6.3281 | 2.268 | 1.84666 / 23.78 | element 3 |
| 6 | 9.2079 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 4.0105 | 2.5184 | 1.8061 / 40.92 | element 4, asphere |
| 9 | -11.4735 | 0.5 | 1.76182 / 26.52 | element 5 |
| 10 | 3.0569 | 0.9411 | air |  |
| 11 | 5.5852 | 1.5226 | 1.6935 / 53.21 | element 6 |
| 12 | 21.9403 | d12 | air | asphere |
| 13 | 24.5302 | 1.8257 | 1.7859 / 44.2 | element 7 |
| 14 | -17.1746 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.8 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.2492E-04 | 1.2214E-06 | 9.4346E-10 |
| 8 | 0 | -6.5411E-04 | -2.8593E-05 | -2.233E-06 |
| 12 | 0 | 9.4936E-04 | 1.5574E-05 | 7.8767E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51498 | mm | 0.0181 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 8.60896 | mm | 0.0344 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 12.88808 | mm | 0.0516 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
