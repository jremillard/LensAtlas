# Miniature camera lens, 6 elements, 3.413 mm, f/1.8

- lens: US9411131B2/embodiment-4
- source: US9411131B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.413
- f_number: 1.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.413 mm at
f/1.8, with a half field of 35 degrees.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03695 | air | stop |
| 2 | 2.96042 | 0.768201 | 1.565 / 58 | element 1, asphere |
| 3 | -8.04403 | 0.614538 | air | asphere |
| 4 | -2.68469 | 0.23 | 1.607 / 26.6 | element 2, asphere |
| 5 | 11.7397 | 0.2 | air | asphere |
| 6 | 3.0209 | 0.242774 | 1.607 / 26.6 | element 3, asphere |
| 7 | 3.8098 | 0.107426 | air | asphere |
| 8 | 4.59701 | 0.389017 | 1.565 / 58 | element 4, asphere |
| 9 | 2.77464 | 0.152513 | air | asphere |
| 10 | 3.76103 | 1.069755 | 1.565 / 58 | element 5, asphere |
| 11 | -0.93087 | 0.094207 | air | asphere |
| 12 | 1.20521 | 0.302415 | 1.583 / 30.2 | element 6, asphere |
| 13 | 0.51729 | 0.8 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.342623 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.41204 | 2.51678E-03 | -2.68429E-02 | 1.83114E-02 | -1.86113E-02 | 0 | 0 |
| 3 | 22.1246 | -3.2684E-02 | -2.15707E-02 | 4.78614E-04 | -3.49623E-03 | 0 | 0 |
| 4 | 2.76665 | 2.07547E-03 | -3.08147E-02 | -4.57583E-03 | 1.73189E-02 | 0 | 0 |
| 5 | 16.1105 | -1.45149E-02 | -1.3928E-02 | -1.61388E-03 | 1.57534E-03 | 0 | 0 |
| 6 | -9.91571 | -1.58152E-02 | -1.22847E-02 | 1.51549E-03 | -2.84623E-03 | 0 | 0 |
| 7 | -4.8333 | -2.2713E-02 | -1.61449E-03 | -4.0983E-03 | 4.36895E-04 | 0 | 0 |
| 8 | -34.016 | -1.77864E-02 | 1.02024E-03 | 9.49453E-04 | -1.51114E-03 | 0 | 0 |
| 9 | -24.683 | -3.52892E-02 | -6.93435E-03 | -7.69417E-04 | -8.55506E-07 | 0 | 0 |
| 10 | -38.5513 | -1.41572E-02 | 7.85769E-03 | -6.02819E-03 | 8.74003E-04 | 4.16615E-04 | -9.47176E-05 |
| 11 | -4.08105 | -3.39946E-02 | 1.67683E-02 | 1.78122E-05 | -2.41133E-04 | -6.4581E-05 | 1.14775E-05 |
| 12 | -15.1279 | -2.17514E-02 | -1.98206E-03 | 1.3092E-03 | -1.32874E-04 | 3.00444E-06 | -8.22279E-09 |
| 13 | -3.55175 | -4.2634E-02 | 1.06661E-02 | -2.1747E-03 | 6.76217E-05 | 2.79173E-05 | -2.40723E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4134 | mm | 0.0137 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.929 | mm | 0.0314 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.578 | mm | 0.0286 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.531 | mm | 0.172 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.422 | mm | 0.107 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.439 | mm | 0.0115 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.855 | mm | 0.0148 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 35 deg | 2.3886 | mm | 0.0478 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 8, 9, 10,
  11, 12, 13 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
