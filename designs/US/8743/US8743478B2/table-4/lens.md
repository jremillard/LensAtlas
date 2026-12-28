# Miniature camera lens, 5 elements, 4.05 mm, f/2.6

- lens: US8743478B2/table-4
- source: US8743478B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 2.6
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.05 mm at f/2.6, with a half field of
34.3 degrees.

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
- Half field: 34.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.194 | air | stop |
| 2 | 1.50692 | 0.496 | 1.544 / 55.9 | element 1, asphere |
| 3 | 48.167 | 0.114 | air | asphere |
| 4 | 12.7361 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.76353 | 0.49 | air | asphere |
| 6 | -1.89175 | 0.323 | 1.634 / 23.8 | element 3, asphere |
| 7 | -2.88442 | 0.097 | air | asphere |
| 8 | 5.2731 | 0.477 | 1.544 / 55.9 | element 4, asphere |
| 9 | -18.7196 | 0.548 | air | asphere |
| 10 | 1.28706 | 0.404 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.12668 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.624 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.290585 | 3.37557E-03 | -1.50709E-02 | 1.2087E-02 | -5.71916E-02 | 0 | 0 |
| 3 | 9.96023 | -5.04837E-02 | 1.96828E-02 | -2.39993E-02 | -3.33644E-02 | 1.23073E-02 | 0 |
| 4 | -20 | -1.20356E-02 | 8.29217E-02 | -2.65473E-02 | -6.80586E-03 | 4.80467E-02 | 0 |
| 5 | 2.49495 | 4.51108E-02 | 4.24263E-02 | 9.10951E-02 | -1.65955E-01 | 1.6455E-01 | 0 |
| 6 | -0.707887 | -5.47589E-02 | 2.55587E-02 | -3.40833E-02 | 4.12585E-02 | -2.83912E-02 | 0 |
| 7 | 3.10741 | -9.59479E-02 | 7.13936E-02 | -1.75694E-02 | 1.27269E-02 | 1.49857E-03 | 0 |
| 8 | -7.17143 | -5.27367E-02 | 9.03915E-03 | -9.53755E-04 | -6.83563E-04 | 3.97972E-04 | 0 |
| 9 | -20 | -4.11369E-03 | -6.8516E-03 | 8.78711E-04 | 2.08012E-04 | -6.10219E-05 | 0 |
| 10 | -3.88861 | -8.40582E-02 | 7.75131E-03 | 5.42326E-04 | -8.36623E-05 | 0 | 0 |
| 11 | -3.41767 | -6.99738E-02 | 1.19781E-02 | -1.74102E-03 | 1.8721E-05 | 1.98415E-05 | -1.05144E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.62 | mm | 0.045 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.92 | mm | 0.0794 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.61 | mm | 0.0609 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -147.94 | mm | 1.18 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
