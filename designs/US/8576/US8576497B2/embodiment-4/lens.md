# Miniature camera lens, 5 elements, 5.1 mm, f/2.38

- lens: US8576497B2/embodiment-4
- source: US8576497B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1
- f_number: 2.38
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 5.1 mm at f/2.38, with a
half field of 37.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.0554 | 1.085 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.70373 | 1.973 | air | asphere |
| 3 | 38.0089 | 1.11 | 1.544 / 55.9 | element 2, asphere |
| 4 | -5.2624 | -0.313 | air | asphere |
| 5 | infinity | 0.373 | air | stop |
| 6 | 3.4125 | 1.489 | 1.544 / 55.9 | element 3, asphere |
| 7 | -24.9256 | 0.412 | air | asphere |
| 8 | 20.4446 | 0.733 | 1.65 / 21.4 | element 4, asphere |
| 9 | 3.0828 | 0.2 | air | asphere |
| 10 | 8.3967 | 0.699 | 1.544 / 55.9 | element 5, asphere |
| 11 | -6.3033 | 3 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 2.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.12882 | 2.47473E-03 | -1.20552E-03 | 6.89489E-05 | -1.30263E-06 | 0 | 0 |
| 2 | -0.767808 | 2.8129E-02 | 8.97961E-04 | 1.59079E-04 | -1.39021E-04 | 0 | 0 |
| 3 | 0 | 9.58911E-03 | -1.42805E-04 | -1.74183E-04 | 4.12714E-05 | 0 | 0 |
| 4 | 3.06084 | -1.49204E-03 | 1.09513E-03 | -3.46372E-04 | 5.68212E-05 | 0 | 0 |
| 6 | -0.466696 | -2.96195E-03 | 7.00515E-04 | -9.1361E-05 | 0 | 0 | 0 |
| 7 | 58.4307 | -8.98662E-03 | -1.14849E-04 | 2.07391E-04 | 0 | 0 | 0 |
| 8 | 38.9361 | -4.06137E-02 | 7.08779E-03 | -7.27012E-04 | 7.1145E-05 | 5.18612E-06 | -1.3117E-06 |
| 9 | -6.94304 | -1.08868E-02 | 1.58815E-03 | 8.28869E-04 | -1.1309E-04 | 0 | 0 |
| 10 | -1 | 1.61698E-02 | 7.42477E-04 | 3.30417E-04 | -8.77015E-05 | 0 | 0 |
| 11 | -32.2847 | 1.03395E-02 | 9.71085E-03 | -1.31574E-03 | 2.47054E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.45 | mm | 0.0356 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.57 | mm | 0.0686 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.62 | mm | 0.045 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.68 | mm | 0.0454 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.73 | mm | 0.0538 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
