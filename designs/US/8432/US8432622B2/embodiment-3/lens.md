# Miniature camera lens, 4 elements, 2.8 mm, f/2

- lens: US8432622B2/embodiment-3
- source: US8432622B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.8 mm at f/2, with a half field of
38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.98937 | 2.1 | 1.634 / 23.8 | element 1, asphere |
| 2 | 1.64147 | 3.153 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | -2.35573 | 0.971 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.01166 | 0.179 | air | asphere |
| 6 | -22.4485 | 0.5 | 1.634 / 23.8 | element 3, asphere |
| 7 | 1.49481 | 0.212 | air | asphere |
| 8 | 3.9783 | 2.11 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.57509 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 1.609 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.735887 | 2.24372E-03 | -2.07802E-04 | 1.11479E-05 | -2.8031E-07 |
| 2 | -0.612549 | 6.34022E-04 | -5.75554E-03 | 9.53804E-04 | -1.2158E-04 |
| 4 | 1.24526 | -9.15033E-02 | 1.3215E-01 | -3.36621E-01 | 2.73675E-01 |
| 5 | -3.39871 | -1.24604E-01 | 6.82073E-02 | -4.9889E-02 | 2.24979E-02 |
| 6 | 11.0877 | -2.46842E-02 | 5.27032E-03 | 4.69719E-03 | -9.97326E-04 |
| 7 | -7.9138 | -1.66611E-02 | 3.53657E-03 | -1.10088E-03 | 1.75648E-04 |
| 8 | -1.57472 | -4.2702E-03 | -9.94687E-04 | 2.62537E-04 | -1.57383E-06 |
| 9 | -0.806301 | 1.70468E-02 | -3.06151E-03 | 8.39128E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.52 | mm | 0.116 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.19 | mm | 0.0175 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.39 | mm | 0.0191 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
