# Miniature camera lens, 5 elements, 3.04 mm, f/2.4

- lens: US8395853B2/table-25
- source: US8395853B2
- example: Table 25, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 2.4
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image pick-up optical system". It
has 5 elements and 8 aspheric surfaces. The focal length is 3.04 mm at f/2.4, with a half field of
36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.089559 | 1 | 1.514 / 56.8 | element 1, asphere |
| 2 | 0.997481 | 3.401 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 6.842058 | 0.876 | 1.535 / 56.3 | element 2, asphere |
| 5 | -3.370533 | 0.114 | air | asphere |
| 6 | 4.607 | 1.207 | 1.517 / 64.2 | element 3 |
| 7 | -2.265 | 0.2 | air |  |
| 8 | -2.496144 | 0.4 | 1.583 / 30.2 | element 4, asphere |
| 9 | 2.453082 | 0.2 | air | asphere |
| 10 | 7.847239 | 0.791 | 1.514 / 56.8 | element 5, asphere |
| 11 | -3.251997 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 0.6 | air |  |
| 14 | infinity | 0.4 | 1.516 / 64.1 |  |
| 15 | infinity | 1.178 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.1454 | 6.87551E-03 | -1.66016E-03 | -1.18811E-04 | 1.27525E-05 | 0 |
| 2 | -1.53296 | 1.1967E-01 | -1.45736E-02 | -6.49388E-04 | 1.67084E-03 | -6.25764E-04 |
| 4 | -7.13555 | -3.15515E-03 | -9.18422E-03 | 6.09842E-03 | -6.56493E-03 | 0 |
| 5 | -7.97938 | -1.91365E-02 | -5.57397E-03 | 3.78801E-03 | -2.25409E-03 | 0 |
| 8 | 1.84091 | -2.86244E-02 | 1.62996E-02 | -5.90648E-03 | 3.90288E-03 | 0 |
| 9 | -1.01356 | -1.95903E-02 | -3.20674E-03 | -1.06387E-03 | 3.05352E-04 | 0 |
| 10 | -41.061 | 4.9346E-02 | -1.86004E-03 | -1.92828E-03 | 5.84932E-05 | 0 |
| 11 | -6.76876 | 1.39819E-02 | 5.43101E-03 | 1.0082E-02 | -2.87325E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.39 | mm | 0.0431 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.35 | mm | 0.0348 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00025 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.06 | mm | 0.0165 | printed | TABLE-US-00025 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.59 | mm | 0.0367 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
