# Miniature camera lens, 5 elements, 4.29 mm, f/2.45

- lens: US8305697B1/embodiment-9
- source: US8305697B1
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.29
- f_number: 2.45
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.29 mm at f/2.45, with a
half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 1.67015 | 0.79 | 1.544 / 55.9 | element 1, asphere |
| 3 | -15.4042 | 0.045 | air | asphere |
| 4 | 100 | 0.303 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.0242 | 0.49 | air | asphere |
| 6 | -51.9858 | 0.327 | 1.634 / 23.8 | element 3, asphere |
| 7 | 46.0082 | 0.295 | air | asphere |
| 8 | -2.79828 | 0.865 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.84927 | 0.306 | air | asphere |
| 10 | -3.8864 | 0.355 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.40071 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.612 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -7.75122 | 2.02762E-01 | -1.81904E-01 | 1.41092E-01 | -3.23979E-02 | -5.21945E-02 | 2.32001E-02 |
| 3 | 1.15569 | -2.12635E-02 | 6.27588E-02 | -2.03616E-01 | 2.85137E-01 | -2.69938E-01 | 7.69446E-02 |
| 4 | 90 | -1.55691E-02 | 1.58889E-02 | 2.37429E-01 | -6.58106E-01 | 6.78827E-01 | -2.84876E-01 |
| 5 | 3.61095 | -3.43223E-02 | 4.43234E-02 | 1.41576E-01 | -3.43372E-01 | 3.36794E-01 | -1.167E-01 |
| 6 | 90 | -1.76515E-01 | -1.56581E-01 | 2.4963E-01 | -2.15516E-01 | 9.10668E-02 | 0 |
| 7 | -71.6403 | -1.09958E-01 | -9.98126E-02 | 1.20811E-01 | -4.93236E-02 | 1.0801E-02 | 0 |
| 8 | 2.97629 | 1.05504E-03 | 8.30786E-02 | -1.74977E-01 | 1.9586E-01 | -9.57501E-02 | 1.79023E-02 |
| 9 | -3.17884 | -1.23063E-01 | 1.13712E-01 | -8.6571E-02 | 4.35265E-02 | -9.72237E-03 | 6.82434E-04 |
| 10 | -44.2392 | -1.67196E-02 | -2.01577E-02 | 8.49463E-03 | -5.71669E-04 | -1.18144E-04 | 1.39048E-05 |
| 11 | -11.0237 | -5.04612E-02 | 1.20365E-02 | -3.87579E-03 | 9.478E-04 | -1.32528E-04 | 7.85591E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.29 | mm | 0.0172 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.92 | mm | 0.0394 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -38.45 | mm | 0.308 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.94 | mm | 0.0155 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.85 | mm | 0.0148 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
