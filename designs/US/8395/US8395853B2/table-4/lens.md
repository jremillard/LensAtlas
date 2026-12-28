# Camera lens, 5 elements, 2.96 mm, f/1.62

- lens: US8395853B2/table-4
- source: US8395853B2
- example: Table 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 1.62
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Largan Precision Co. from the patent "Image pick-up optical system". It has 5
elements and 6 aspheric surfaces. The focal length is 2.96 mm at f/1.62, with a half field of 37.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.219653 | 1 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.338737 | 3.777 | air | asphere |
| 3 | infinity | 0.13 | air | stop |
| 4 | -25.459161 | 0.907 | 1.535 / 56.3 | element 2, asphere |
| 5 | -3.451279 | 0.07 | air | asphere |
| 6 | 3.974 | 3.05 | 1.729 / 54.7 | element 3 |
| 7 | -3.974 | 0.01 | air |  |
| 8 | -3.971 | 0.4 | 1.847 / 23.8 | element 4 |
| 9 | 5.96 | 0.367 | air |  |
| 10 | 3.283615 | 1.548 | 1.53 / 55.8 | element 5, asphere |
| 11 | 30.129603 | 0.9 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.516 / 64.1 |  |
| 15 | infinity | 0.173 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.63631 | 9.28772E-03 | -1.44409E-03 | 6.84836E-05 | -3.59071E-06 | 0 |
| 2 | -2.16471 | 1.0622E-01 | -2.57617E-02 | 8.81116E-03 | -9.45191E-04 | -8.33269E-05 |
| 4 | 0 | 3.95681E-03 | 2.24058E-03 | -3.71702E-04 | 1.257E-04 | 0 |
| 5 | -4.26661 | -1.1268E-02 | 3.78249E-03 | -1.12571E-03 | 2.73025E-04 | 0 |
| 10 | -9.46205 | 2.63974E-02 | -3.92346E-03 | 1.89535E-04 | -2.88799E-05 | 0 |
| 11 | -1 | 2.31453E-02 | 5.1478E-03 | -1.57901E-03 | 9.10225E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.36 | mm | 0.0589 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.25 | mm | 0.026 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.76 | mm | 0.0221 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.82 | mm | 0.0546 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
