# Zoom lens, 6 elements, 5.01 to 15 mm, f/2.8 to 3.7

- lens: US6069743A/example-10
- source: US6069743A
- example: Example 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.01 to 15
- f_number: 2.8 to 3.7
- half_field_deg: 31.4 to 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 5
aspheric surfaces. The focal length is 5.01 to 15 mm at f/2.8 to 3.7, with a half field of 31.4 to
11.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d8 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.01 | 2.8 | 31.4 | 0.61 | 11.061 | 4.658 | 1.076 | 3.73 | 1.001681 |
| 2 | 10.01 | 3.3 | 17 | 7.58 | 3.944 | 2.48 | 2.361 | 4.72 | 1.004268 |
| 3 | 15 | 3.7 | 11.55 | 10.811 | 0.8 | 0.8 | 3.319 | 5.45 | 0.996624 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.681757 | 0 | 1001 / -3.45 | diffractive layer, asphere |
| 2 | 20.681952 | 2.9 | 1.694 / 56.29 | element 1, asphere |
| 3 | 161.088 | d3 | air |  |
| 4 | 73.4 | 0.75 | 1.7725 / 49.6 | element 2 |
| 5 | 4.35 | 2.86 | air |  |
| 6 | -19.55 | 3.1 | 1.7225 / 29.23 | element 3 |
| 7 | -11.213 | d7 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | 5.271 | 2.94 | 1.58913 / 61.14 | element 4, asphere |
| 10 | -22.356 | 0.25 | air |  |
| 11 | 9.604 | 0.7 | 1.84666 / 23.78 | element 5 |
| 12 | 4.188 | d12 | air |  |
| 13 | 7.579 | 3.96 | 1.56384 / 60.67 | element 6, asphere |
| 14 | 47.732 | d14 | air |  |
| 15 | infinity | 2.88 | 1.51633 / 64.14 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 6.4757E-08 | -6.9089E-10 | -9.889E-12 | -1.5273E-13 |
| 2 | -1 | 6.0032E-08 | -6.474E-10 | -1.0896E-11 | -1.4525E-13 |
| 7 | 0 | -3.7387E-04 | -6.4515E-06 | -3.1567E-07 | -1.0844E-08 |
| 9 | 0 | -7.2871E-04 | -1.8543E-05 | -3.4509E-07 | -8.6695E-09 |
| 13 | 0 | -2.5262E-04 | -1.2152E-05 | 2.0869E-06 | -8.9308E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.01 | mm | 0.02 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 10.01 | mm | 0.04 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent describes the diffractive surface as a thin layer with the index 1001 and the Abbe
  number -3.45, whose two faces have nearly the same radius. The layer is in the table as printed.
