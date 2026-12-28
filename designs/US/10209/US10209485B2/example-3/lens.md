# Miniature camera lens, 4 elements, 2.49 mm, f/2.1

- lens: US10209485B2/example-3
- source: US10209485B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.49
- f_number: 2.1
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.49 mm at f/2.1, with a half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.142 | air | stop |
| 2 | 1.176 | 0.428 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 3.913 | 0.312 | air | asphere |
| 4 | -5.096 | 0.221 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 22.954 | 0.18 | air | asphere |
| 6 | -3.62 | 0.645 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -0.655 | 0.052 | air | asphere |
| 8 | 2.191 | 0.367 | 1.5348 / 55.66 | element 4, asphere |
| 9 | 0.57 | 0.313 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.844E-03 | -2.01E-01 | 8.596E-01 | -1.904E+00 | 0 | 0 | 0 |
| 3 | 0 | -9.705E-02 | -4.258E-01 | 4.119E-01 | -1.982E+00 | 5.995E-01 | 0 | 0 |
| 4 | 0 | -5.671E-01 | -1.065E+00 | 3.7E+00 | -9.742E+00 | 1.279E+01 | 0 | 0 |
| 5 | 63.57 | -2.374E-01 | -6.236E-01 | 1.897E+00 | -2.771E+00 | 3.163E+00 | -3.5E-01 | 0 |
| 6 | 0 | 3.707E-01 | -5.897E-01 | 5.894E-01 | -2.889E-01 | 4.576E-02 | 0 | 0 |
| 7 | -4.189 | -2.664E-01 | 6.425E-01 | -9.472E-01 | 1.32E+00 | -1.098E+00 | 4.487E-01 | -7.126E-02 |
| 8 | 0 | -5.021E-01 | 4.282E-01 | -3.894E-01 | 2.952E-01 | -1.319E-01 | 3.033E-02 | -2.807E-03 |
| 9 | -4.749 | -2.388E-01 | 2.114E-01 | -1.569E-01 | 7.762E-02 | -2.385E-02 | 4.043E-03 | -2.842E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.49 | mm | 0.00996 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.39 | mm | 0.0511 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.39 | mm | 0.0111 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.56 | mm | 0.0125 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 2.24565): printed ih 2.30 at ω 42°, the table's surfaces give
  2.246; f and element focal lengths agree, so probably a nominal or differently corrected image
  height.
