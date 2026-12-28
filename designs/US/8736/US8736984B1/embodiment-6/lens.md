# Miniature camera lens, 5 elements, 2.4 mm, f/2.4

- lens: US8736984B1/embodiment-6
- source: US8736984B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- f_number: 2.4
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.4 mm at f/2.4, with a
half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.043 | air | stop |
| 2 | 1.117 | 0.516 | 1.535 / 55.7 | element 1, asphere |
| 3 | 105.583 | 0.111 | air | asphere |
| 4 | 4.851 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.414 | 0.19 | air | asphere |
| 6 | -4.164 | 0.269 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.771 | 0.094 | air | asphere |
| 8 | -0.488 | 0.23 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.651 | 0.03 | air | asphere |
| 10 | 1.115 | 0.431 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.665 | 0.406 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.17054 | -4.838E-02 | 1.4494E-01 | -2.2044E+00 | 6.2801E+00 | -8.8733E+00 | -7.831E+00 | 0 |
| 3 | 50 | -4.8943E-01 | -5.0622E-01 | -6.8739E-01 | 1.0068E+00 | 2.6806E+00 | -6.1756E+00 | 0 |
| 4 | -22.068 | -1.1033E+00 | -8.5134E-01 | 5.1565E-01 | -6.8162E-01 | 3.0547E+01 | -3.8423E+01 | 0 |
| 5 | -6.9482 | -3.1171E-01 | -5.4968E-01 | -3.5896E-01 | 8.6168E+00 | -3.1964E+01 | 3.7944E+01 | 0 |
| 6 | -18.885 | -1.6223E-02 | -1.0249E+00 | 6.2046E+00 | -7.1275E+00 | -1.9058E+01 | 3.6872E+01 | -1.8482E+01 |
| 7 | -4.2636 | 1.4572E-01 | -4.624E-01 | 3.5115E+00 | -4.4962E+00 | 5.2491E+00 | -5.5174E+00 | 0 |
| 8 | -4.3834 | 9.1175E-01 | -9.7392E-01 | 3.9499E+00 | -1.7933E+01 | 3.816E+01 | -3.9044E+01 | 1.5195E+01 |
| 9 | -4.6331 | -1.1822E-01 | 2.1791E+00 | -5.3415E+00 | 8.6308E+00 | -8.5135E+00 | 3.7306E+00 | -3.3764E-01 |
| 10 | -7.131 | -1.4359E+00 | 3.8704E+00 | -7.8978E+00 | 1.0973E+01 | -8.9475E+00 | 3.8502E+00 | -6.7876E-01 |
| 11 | -5.273 | -6.3299E-01 | 1.2363E+00 | -1.968E+00 | 2.0604E+00 | -1.3329E+00 | 4.7719E-01 | -7.1456E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.11 | mm | 0.0169 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.22 | mm | 0.0258 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.75 | mm | 0.054 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.62 | mm | 0.037 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
