# Wide-angle lens, 8 elements, 2.1 mm, f/2.87

- lens: US10627607B2/embodiment-4
- source: US10627607B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.87
- half_field_deg: 66.52
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus including the same". It has 8 elements and 16 aspheric surfaces. The focal
length is 2.1 mm at f/2.87, with a half field of 66.52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.554 | 1.08 | 1.5441 / 56.09 | element 1, asphere |
| 2 | 4.401 | 3.436 | air | asphere |
| 3 | -6.881 | 1.668 | 1.65038 / 21.52 | element 2, asphere |
| 4 | -87.673 | 0.1 | air | asphere |
| 5 | -198.122 | 1.494 | 1.63493 / 23.89 | element 3, asphere |
| 6 | -5.977 | 0.215 | air | asphere |
| 7 | 2.797 | 1.243 | 1.5441 / 56.09 | element 4, asphere |
| 8 | 24.952 | 0.393 | air | asphere |
| 9 | infinity | 0.266 | air | stop in the patent, stop |
| 10 | 11.087 | 1.196 | 1.5441 / 56.09 | element 5, asphere |
| 11 | -2.221 | 0.025 | air | asphere |
| 12 | -2.014 | 0.28 | 1.65038 / 21.52 | element 6, asphere |
| 13 | 21.007 | 0.102 | air | asphere |
| 14 | 4.236 | 0.893 | 1.5348 / 55.71 | element 7, asphere |
| 15 | -3.81 | 0.05 | air | asphere |
| 16 | 2.858 | 0.864 | 1.5348 / 55.71 | element 8, asphere |
| 17 | 1.351 | 0.38 | air | asphere |
| 18 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.525 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -10 | 5.3833E-03 | -2.8836E-04 | 7.7247E-06 | -1.1142E-07 | 7.2876E-10 |
| 2 | -0.6849 | 8.0491E-03 | 2.3862E-04 | -5.5343E-05 | 2.587E-07 | 6.558E-08 |
| 3 | 0 | 3.4931E-04 | 2.6836E-05 | -3.7397E-09 | 0 | 0 |
| 4 | 0 | -4.9232E-05 | -9.7557E-06 | 0 | 0 | 0 |
| 5 | 35 | 4.7503E-04 | 1.7986E-05 | 0 | 0 | 0 |
| 6 | -6.689 | 5.5556E-04 | -3.4418E-05 | 6.9002E-06 | 0 | 0 |
| 7 | -0.2081 | -1.6342E-03 | -5.9719E-04 | -1.5857E-04 | -1.087E-04 | 0 |
| 8 | 0 | -7.0778E-03 | -3.5825E-03 | 5.8982E-04 | -5.4109E-05 | 0 |
| 10 | -0.125 | -1.8595E-02 | 1.7433E-02 | -3.7087E-02 | 3.0467E-02 | 0 |
| 11 | 1.7037 | -3.7158E-02 | -1.6986E-02 | -4.2818E-02 | 3.0813E-02 | 0 |
| 12 | 1.2046 | 9.174E-03 | -3.9289E-02 | 6.5257E-04 | 9.395E-03 | 0 |
| 13 | 0.1198 | -5.4959E-02 | 2.3769E-02 | -5.2484E-03 | 9.5539E-04 | 0 |
| 14 | 4.6052 | -2.4193E-02 | -1.7115E-02 | 1.124E-03 | 0 | 0 |
| 15 | -36.383 | 5.0739E-02 | -3.1571E-02 | 4.9303E-03 | -1.8658E-04 | 0 |
| 16 | 0.099 | -9.6163E-02 | -1.5918E-03 | 3.5869E-03 | -3.4109E-04 | 0 |
| 17 | -5.7615 | -2.784E-02 | 2.0935E-03 | -5.2747E-05 | -3.5246E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.41 | mm | 0.0673 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.68 | mm | 0.0774 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.68 | mm | 0.0454 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.81 | mm | 0.0225 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 3.9 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.99 | mm | 0.0479 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
