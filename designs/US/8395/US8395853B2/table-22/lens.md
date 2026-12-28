# Miniature camera lens, 5 elements, 2.95 mm, f/3.2

- lens: US8395853B2/table-22
- source: US8395853B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 3.2
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image pick-up optical system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.95 mm at f/3.2, with a half field of
37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.820541 | 0.353 | 1.535 / 56.3 | element 1, asphere |
| 2 | 0.947146 | 1.018 | air | asphere |
| 3 | infinity | 0.131 | air | stop |
| 4 | 14.450033 | 0.534 | 1.633 / 23.4 | element 2, asphere |
| 5 | -5.590577 | 0.077 | air | asphere |
| 6 | 2.673688 | 1.067 | 1.678 / 55.2 | element 3, asphere |
| 7 | -1.986754 | 0.119 | air | asphere |
| 8 | -1.618068 | 0.397 | 1.633 / 23.4 | element 4, asphere |
| 9 | 5.720008 | 0.628 | air | asphere |
| 10 | 2.525736 | 0.767 | 1.53 / 55.8 | element 5, asphere |
| 11 | -24.209402 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 0.6 | air |  |
| 14 | infinity | 0.4 | 1.516 / 64.1 |  |
| 15 | infinity | 0.786 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.02743 | -2.18346E-04 | -5.15389E-03 | 1.23118E-03 | -5.96436E-04 | 0 |
| 2 | -1.17071 | 1.54129E-01 | -4.15248E-03 | 2.13766E-01 | -2.67983E-01 | 1.30021E-01 |
| 4 | 0 | 2.73381E-02 | 8.45374E-03 | 2.98734E-02 | -7.84155E-02 | 0 |
| 5 | -10.0006 | -7.96653E-03 | 4.18244E-03 | 1.78839E-02 | -2.97213E-02 | 0 |
| 6 | 0.0335653 | 3.63328E-03 | 1.73742E-03 | -5.03317E-03 | 0 | 0 |
| 7 | -0.233931 | -4.04899E-03 | 3.79021E-03 | -2.21949E-03 | -1.2186E-03 | 0 |
| 8 | -1.10297 | 1.98493E-03 | -6.00284E-03 | 1.05007E-04 | -2.98894E-03 | 0 |
| 9 | 6.84803 | 2.80835E-03 | 1.7725E-02 | -1.2663E-03 | -4.83561E-04 | 0 |
| 10 | -5.86084 | 2.78935E-02 | -2.47399E-03 | 5.67226E-04 | -1.87051E-04 | 0 |
| 11 | -1 | 4.70263E-02 | 2.88925E-03 | -8.41144E-04 | -1.98662E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.85 | mm | 0.0228 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.44 | mm | 0.0515 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.85 | mm | 0.0148 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.95 | mm | 0.0156 | printed | TABLE-US-00022 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.36 | mm | 0.0349 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
