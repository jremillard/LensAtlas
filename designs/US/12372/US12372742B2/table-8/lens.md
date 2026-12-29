# Miniature camera lens, 5 elements, 2.46 mm, f/1.8

- lens: US12372742B2/table-8
- source: US12372742B2
- example: Table 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.46
- f_number: 1.8
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Wide-field imaging lens
and optical image capturing device for electronic mobile devices". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.46 mm at f/1.8, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0002372 | air |  |
| 2 | 9.194 | 0.64 | 1.743 / 49.3 | element 1, asphere |
| 3 | -7.803 | 0.088 | air | asphere |
| 4 | 3.742 | 0.299 | 1.671 / 19.25 | element 2, asphere |
| 5 | 1.523 | 0.085 | air | asphere |
| 6 | 1.374 | 0.533 | 1.743 / 49.3 | element 3, asphere |
| 7 | 3.115 | 0.383 | air | asphere |
| 8 | -3.343 | 0.596 | 1.743 / 49.3 | element 4, asphere |
| 9 | -0.846 | 0.049 | air | asphere |
| 10 | 2.627 | 0.373 | 1.69 / 31.02 | element 5, asphere |
| 11 | 0.701 | 0.646 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 63.934 | -9.6212E-02 | -5.2263E-02 | 0 | 0 |
| 3 | 60.966 | -2.3287E-01 | 1.129E-01 | 0 | 0 |
| 4 | 12.658 | -2.4258E-01 | 1.0607E-01 | 4.7867E-02 | -9.7986E-02 |
| 5 | -14.704 | -3.9891E-02 | 1.5011E-01 | -1.5508E-01 | 5.9947E-02 |
| 6 | -9.6439 | -4.3622E-02 | -3.708E-03 | 0 | 0 |
| 7 | -1.0356 | -5.8072E-02 | -6.8305E-02 | 0 | 0 |
| 8 | 4.2287 | 1.9805E-01 | -5.7716E-02 | 0 | 0 |
| 9 | -5.1957 | -3.2105E-02 | 5.3275E-02 | 0 | 0 |
| 10 | 2.798 | -2.1212E-01 | -3.5094E-02 | 0 | 0 |
| 11 | -5.649 | -1.0197E-01 | 1.378E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.46 | mm | 0.00984 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.77 | mm | 0.0462 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.04 | mm | 0.0323 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.51 | mm | 0.0121 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field.
