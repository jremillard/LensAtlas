# Zoom lens, 8 elements, 5.505 to 15.81 mm, f/2.79 to 4.33

- lens: US6185048B1/example-9
- source: US6185048B1
- example: Example 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.505 to 15.81
- f_number: 2.79 to 4.33
- half_field_deg: 31.7 to 12.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 5.505 to 15.81 mm at f/2.79 to 4.33, with a half field of
31.7 to 12.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.505 | 2.786 | 31.7 | 1.1566 | 8.2383 | 5.6465 | 2.0735 | 5.186134 |
| 2 | 9.528 | 3.348 | 19.65 | 5.4711 | 3.9238 | 3.6256 | 3.422 | 5.858566 |
| 3 | 15.81 | 4.33 | 12.15 | 8.0959 | 1.3 | 0.936 | 4.4638 | 7.508443 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.0896 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 14.7521 | 3.0968 | 1.60311 / 60.64 | element 2 |
| 3 | -7692.3867 | d3 | air |  |
| 4 | -76.4386 | 0.84 | 1.7725 / 49.6 | element 3 |
| 5 | 4.8598 | 1.8112 | air |  |
| 6 | 18.2814 | 1.7596 | 1.80518 / 25.42 | element 4 |
| 7 | infinity | d7 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | 7.34 | 2.6421 | 1.58913 / 61.18 | element 5, asphere |
| 10 | -22.1205 | 0.15 | air |  |
| 11 | 8.0241 | 1.9734 | 1.72916 / 54.68 | element 6 |
| 12 | 52.4926 | 0.15 | air |  |
| 13 | 14.0423 | 0.7 | 1.84666 / 23.78 | element 7 |
| 14 | 4.0797 | d14 | air |  |
| 15 | 10.182 | 1.7446 | 1.58913 / 61.14 | element 8, asphere |
| 16 | 1133.033 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -5.8146E-04 | -3.5256E-07 | -1.11E-06 | 9.7216E-09 |
| 9 | -0.2184 | -5.1506E-04 | -2.2707E-06 | 2.5686E-07 | -1.0482E-08 |
| 15 | 0 | -2.263E-04 | -1.7763E-05 | -1.5096E-06 | 9.3766E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.505 | mm | 0.022 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 9.528 | mm | 0.0381 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 15.81 | mm | 0.0632 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
