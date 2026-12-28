# Miniature camera lens, 4 elements, 2.86 mm, f/2.25

- lens: US9104012B2/embodiment-1
- source: US9104012B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.25
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.86 mm at f/2.25, with a half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.101 | air | stop |
| 2 | 1.332 | 0.52 | 1.544 / 55.9 | element 1, asphere |
| 3 | 221.659 | 0.118 | air | asphere |
| 4 | -6.924 | 0.367 | 1.64 / 23.3 | element 2, asphere |
| 5 | 6.837 | 0.373 | air | asphere |
| 6 | -1.685 | 0.327 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.824 | 0.464 | air | asphere |
| 8 | 4.003 | 0.301 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.953 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.237 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.8689 | 4.391E-02 | -3.804E-01 | 1.3458E+00 | -2.5468E+00 | 0 | 0 | 0 |
| 3 | -89.999 | -2.532E-01 | -5.9623E-01 | 6.731E-01 | -5.8332E-01 | 0 | 0 | 0 |
| 4 | -68.458 | -3.3479E-01 | -3.7789E-01 | 1.2012E-01 | 2.0032E+00 | -1.1766E+00 | 0 | 0 |
| 5 | 55.303 | -2.6259E-02 | -2.1465E-01 | 3.1374E-01 | -1.1221E-01 | 7.955E-02 | 0 | 0 |
| 6 | 2.8299 | 1.593E-01 | -2.1527E-01 | -2.6635E-01 | 4.0907E-01 | 1.3282E+00 | -2.6197E+00 | 1.2826E+00 |
| 7 | -2.6666 | -8.0285E-02 | -8.9295E-01 | 4.6881E+00 | -1.2938E+01 | 1.9129E+01 | -1.3273E+01 | 3.4166E+00 |
| 8 | 2.5 | -3.8713E-01 | 2.0065E-01 | -1.5948E-03 | -3.8876E-02 | 1.6849E-02 | -3.0733E-03 | 2.1475E-04 |
| 9 | -5.0759 | -2.3652E-01 | 1.6247E-01 | -8.2849E-02 | 2.75E-02 | -5.431E-03 | 5.1898E-04 | -1.1954E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.46 | mm | 0.0197 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.32 | mm | 0.0426 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.62 | mm | 0.021 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.38 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
