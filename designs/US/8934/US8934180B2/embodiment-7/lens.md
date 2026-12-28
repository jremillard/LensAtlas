# Miniature camera lens, 5 elements, 2.16 mm, f/2.65

- lens: US8934180B2/embodiment-7
- source: US8934180B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.16
- f_number: 2.65
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.16 mm at f/2.65, with a half field
of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.022 | air | stop |
| 2 | 1.46 | 0.35 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.284 | 0.169 | air | asphere |
| 4 | -2.145 | 0.365 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.233 | 0.084 | air | asphere |
| 6 | -0.862 | 0.354 | 1.64 / 23.3 | element 3, asphere |
| 7 | -2.525 | 0.089 | air | asphere |
| 8 | -1.761 | 0.234 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.543 | 0.03 | air | asphere |
| 10 | 0.832 | 0.599 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.697 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.0148 | 9.4745E-02 | -1.0377E+00 | 1.5695E+00 | -1.532E+01 | 1.1215E+00 | -5.0663E+00 | 0 |
| 3 | -50 | -5.5064E-01 | -1.1857E+00 | 1.6404E+00 | -8.592E+00 | -9.7985E+00 | 9.5226E+00 | 0 |
| 4 | -13.882 | -4.9913E-01 | 3.0202E-01 | -1.1353E+01 | 4.4082E+01 | -1.152E+02 | 1.0647E+02 | 0 |
| 5 | -12.724 | -1.2374E+00 | 4.7879E-01 | -9.2022E-01 | 3.3198E+00 | -4.7939E-01 | -8.3765E+00 | 0 |
| 6 | -1.1761 | -1.3413E+00 | 2.6204E+00 | -1.5028E+00 | 9.6737E+00 | -2.3962E+01 | 1.7381E+01 | 0 |
| 7 | -5.5874 | -8.6927E-01 | 1.5257E+00 | -3.1413E-01 | -6.954E-01 | 7.7291E-01 | 3.94E-02 | 0 |
| 8 | -50 | 1.5795E+00 | -5.6449E+00 | 1.2788E+01 | -2.0501E+01 | 1.8404E+01 | -6.9367E+00 | 0 |
| 9 | -0.78824 | 1.5796E+00 | -2.2189E+00 | 8.9487E-01 | 6.0618E-01 | -7.4746E-01 | 2.8554E-01 | -5.1438E-02 |
| 10 | -2.8042 | -9.0088E-01 | 1.4353E+00 | -1.5399E+00 | 1.0396E+00 | -3.995E-01 | 8.1205E-02 | -9.9984E-03 |
| 11 | -3.7464 | -3.5209E-01 | 4.2447E-01 | -3.8755E-01 | 2.1815E-01 | -7.1642E-02 | 1.2328E-02 | -8.56E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.16 | mm | 0.00864 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.91 | mm | 0.0153 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.67 | mm | 0.0374 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.23 | mm | 0.0178 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.61 | mm | 0.133 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 13.98 | mm | 0.112 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
