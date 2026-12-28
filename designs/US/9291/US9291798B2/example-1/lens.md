# Miniature camera lens, 6 elements, 8.881 mm, f/2.4

- lens: US9291798B2/example-1
- source: US9291798B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.881
- f_number: 2.4
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 8.881 mm at f/2.4, with a half field of 41.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.355 | air | stop |
| 2 | 4.275 | 1.484 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -15.055 | 0.04 | air | asphere |
| 4 | 46.74 | 0.65 | 1.6142 / 25.58 | element 2, asphere |
| 5 | 5.159 | 0.913 | air | asphere |
| 6 | 13.263 | 0.909 | 1.5346 / 56.16 | element 3, asphere |
| 7 | 24.871 | 0.751 | air | asphere |
| 8 | -5.6 | 1.182 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -2.67 | 0.07 | air | asphere |
| 10 | 12.443 | 1 | 1.6142 / 25.58 | element 5, asphere |
| 11 | 6.123 | 1.33 | air | asphere |
| 12 | 81.918 | 1.325 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 4.725 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.567 / 37.8 |  |
| 15 | infinity | 0.746 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.869E-04 | -2.818E-04 | 4.033E-05 | -2.35E-05 | 0 | 0 | 0 |
| 3 | 0 | 7.232E-03 | -2.373E-03 | -1.98E-04 | 4.933E-05 | 0 | 0 | 0 |
| 4 | 0 | 4.714E-03 | -2.894E-04 | -6.14E-04 | 9.916E-05 | 0 | 0 | 0 |
| 5 | 0 | -2.93E-03 | 2.261E-03 | -4.693E-04 | 4.284E-05 | 0 | 0 | 0 |
| 6 | 0 | -8.477E-03 | 6.556E-04 | -5.132E-05 | 5.286E-06 | 0 | 0 | 0 |
| 7 | 0 | -7.907E-03 | 1.565E-04 | 1.343E-06 | 1.241E-06 | 0 | 0 | 0 |
| 8 | 0 | -7.308E-03 | 1.093E-03 | 1.485E-05 | -4.03E-06 | 0 | 0 | 0 |
| 9 | -2.767 | -7.899E-03 | 6.571E-04 | 3.6E-05 | -1.909E-06 | -1.356E-07 | 5.08E-09 | 0 |
| 10 | 0 | 1.061E-03 | -4.49E-04 | 2.227E-05 | -1.009E-06 | 2.131E-08 | 0 | 0 |
| 11 | 0 | -3.841E-03 | -2.241E-05 | 6.595E-07 | 1.18E-09 | -2.17E-10 | 1.563E-12 | 0 |
| 12 | 0 | -5.323E-03 | 1.227E-04 | 1.826E-06 | -7.68E-08 | 6.37E-10 | -4.811E-12 | 8.557E-14 |
| 13 | -8.787 | -3.454E-03 | 7.714E-05 | -2.206E-06 | 4.482E-08 | -4.674E-10 | 2.973E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.881 | mm | 0.0355 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.3 deg | 7.902 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
