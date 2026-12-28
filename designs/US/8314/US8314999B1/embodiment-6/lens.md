# Miniature camera lens, 4 elements, 3.83 mm, f/2.75

- lens: US8314999B1/embodiment-6
- source: US8314999B1
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.75
- half_field_deg: 28.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.83 mm at f/2.75, with a half field
of 28.3 degrees.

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
- Half field: 28.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.52895 | 0.513 | 1.535 / 56.3 | element 1, asphere |
| 2 | -15.3676 | -0.027 | air | asphere |
| 3 | infinity | 0.073 | air | stop |
| 4 | 8.1301 | 0.648 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.42543 | 0.638 | air | asphere |
| 6 | 3.9249 | 0.499 | 1.535 / 56.3 | element 3, asphere |
| 7 | 2.17676 | 0.238 | air | asphere |
| 8 | 2.37654 | 0.836 | 1.535 / 56.3 | element 4, asphere |
| 9 | 1.82438 | 0.4 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.189 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.26859 | 1.41224E-01 | -1.75031E-01 | -8.93084E-02 | -1.30822E-01 | 2.20316E-01 | 2.35874E-01 | -3.42984E-01 |
| 2 | -1 | -3.38394E-01 | 3.73736E-01 | -1.14529E-01 | -1.43376E-01 | 1.2232E-01 | 9.72114E-02 | -4.90819E-01 |
| 4 | -1 | -2.36535E-01 | 4.79449E-01 | -8.89781E-02 | 1.65594E-01 | -5.04999E-01 | 1.52551E-01 | 2.26024E-01 |
| 5 | 1.29575 | -1.43249E-02 | 1.95167E-01 | -1.57301E-01 | 2.50928E-01 | -3.95636E-02 | 2.69577E-01 | -3.35041E-01 |
| 6 | -1.57211 | -1.31714E-01 | -8.8609E-02 | 1.52146E-01 | -1.50142E-01 | 0 | 0 | 0 |
| 7 | -20 | -1.03036E-01 | 5.18869E-02 | -3.83069E-02 | 1.56975E-03 | 2.50709E-03 | -5.42322E-04 | 0 |
| 8 | -0.0259529 | -4.81091E-01 | 4.57838E-01 | -3.34667E-01 | 1.27528E-01 | -2.0212E-02 | 6.84134E-04 | 0 |
| 9 | -1.13775 | -3.33373E-01 | 2.30791E-01 | -1.13932E-01 | 3.00687E-02 | -3.96736E-03 | 2.11144E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.57 | mm | 0.0446 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.15 | mm | 0.0812 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -31.08 | mm | 0.249 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
