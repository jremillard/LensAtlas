# Miniature camera lens, 5 elements, 2.88 mm, f/2.3

- lens: US8675289B2/embodiment-3
- source: US8675289B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.3
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.88 mm at f/2.3, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.39373 | 0.394 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.04 | 0.182 | air | asphere |
| 4 | 4.3712 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.9049 | 0.129 | air | asphere |
| 6 | 15.9975 | 0.48 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.45673 | 0.338 | air | asphere |
| 8 | -0.56602 | 0.255 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.83717 | 0.044 | air | asphere |
| 10 | 1.43531 | 0.889 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.21931 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.185051 | -7.77504E-03 | 9.9523E-02 | -4.15913E-01 | 7.5566E-01 | -1.10184E+00 | 8.55184E-02 | 0 |
| 3 | 6.3779 | -1.89367E-01 | 7.60915E-02 | -2.96614E-01 | -3.97646E-01 | 2.45857E-02 | -1.22676E-01 | 0 |
| 4 | -35.4402 | -5.66709E-01 | 5.97398E-01 | -1.56376E+00 | 1.05642E+00 | -4.66058E-02 | 7.84948E-02 | 0 |
| 5 | -15.9011 | -2.89351E-01 | 3.37796E-01 | -5.44509E-01 | 1.40429E-01 | -3.73841E-02 | 1.5283E-02 | 0 |
| 6 | 3 | -2.0138E-01 | 2.42902E-02 | 5.56528E-01 | -3.23131E-01 | -1.70491E+00 | 2.94968E+00 | -1.818E+00 |
| 7 | 1.3747 | -1.28476E-02 | -3.11547E-02 | 1.03632E-01 | 6.98422E-01 | -5.05758E-01 | -2.83938E-05 | 0 |
| 8 | -2.94475 | -2.78727E-02 | -7.78204E-01 | 1.45683E+00 | -1.17693E+00 | 1.70758E-01 | 4.02431E-01 | -4.23905E-01 |
| 9 | -0.668855 | 3.7156E-01 | -3.73546E-01 | 1.2639E-01 | 2.21642E-01 | -1.15747E-01 | -1.50455E-01 | 1.24269E-01 |
| 10 | -16.7852 | -2.33048E-01 | 9.49787E-02 | -4.97539E-02 | 1.31271E-02 | 5.80171E-03 | -3.6311E-04 | -7.23386E-04 |
| 11 | -6.5712 | -8.99262E-02 | 4.08789E-02 | -1.9013E-02 | 5.60792E-03 | -9.91278E-04 | 8.42196E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.31 | mm | 0.0345 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 33.06 | mm | 0.264 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
