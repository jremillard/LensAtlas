# Miniature camera lens, 5 elements, 4.61 mm, f/2.8

- lens: US8649112B2/embodiment-1
- source: US8649112B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.61
- f_number: 2.8
- half_field_deg: 31.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 4.61 mm at f/2.8, with a half field of 31.1
degrees.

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
- Half field: 31.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.282 | air | stop |
| 2 | 1.35285 | 0.493 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.9599 | 0.07 | air | asphere |
| 4 | 2.81013 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.48188 | 0.335 | air | asphere |
| 6 | 577.63144 | 0.538 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.58488 | 0.545 | air | asphere |
| 8 | -0.54192 | 0.24 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.78854 | 0.07 | air | asphere |
| 10 | 9.4077 | 1.5 | 1.544 / 55.9 | element 5, asphere |
| 11 | -81.0373 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.372 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.356659 | -3.67702E-03 | 1.67469E-02 | -5.06091E-02 | 8.25083E-02 | -5.52267E-02 | 0 | 0 |
| 3 | 0.937809 | -2.04986E-02 | 4.25767E-02 | 2.73708E-02 | -1.05083E-01 | 0 | 0 | 0 |
| 4 | -16.0043 | -6.02286E-02 | 6.78411E-02 | 3.59358E-02 | -1.48163E-01 | 0 | 0 | 0 |
| 5 | -0.659159 | -9.32053E-02 | 1.96354E-01 | -6.25513E-02 | 1.19428E-01 | 0 | 0 | 0 |
| 6 | 2.00002 | -7.78799E-02 | 3.87763E-02 | 1.71683E-02 | 9.15411E-02 | -2.08048E-02 | -3.77529E-03 | -3.61524E-04 |
| 7 | 2 | -7.56473E-02 | 7.55698E-02 | 8.23798E-02 | -4.123E-02 | 0 | 0 | 0 |
| 8 | -1.29328 | 2.76599E-01 | 2.63747E-02 | -3.94709E-02 | -6.07634E-02 | 1.26448E-02 | 0 | 0 |
| 9 | -1.54006 | 2.10996E-01 | -1.98068E-02 | -2.69406E-02 | -7.36789E-03 | 3.24229E-03 | 0 | 0 |
| 10 | -50 | -8.32796E-02 | 7.0307E-04 | -2.74733E-03 | 1.52066E-03 | 0 | 0 | 0 |
| 11 | -1 | -1.70494E-02 | -3.48853E-03 | -1.13191E-04 | 7.05033E-05 | -2.07615E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.61 | mm | 0.0184 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.27 | mm | 0.0422 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.73 | mm | 0.0378 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.85 | mm | 0.0388 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.58 | mm | 0.125 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
