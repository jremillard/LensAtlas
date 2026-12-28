# Miniature camera lens, 5 elements, 2.8 mm, f/1.65

- lens: US8717687B2/embodiment-1
- source: US8717687B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 1.65
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.8 mm at f/1.65, with a half field of 38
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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.133 | air | stop |
| 2 | 2.09886 | 0.524 | 1.544 / 55.9 | element 1, asphere |
| 3 | -13.4082 | 0.148 | air | asphere |
| 4 | 20.0546 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.64173 | 0.137 | air | asphere |
| 6 | infinity | 0.14 | air |  |
| 7 | 3.2877 | 0.423 | 1.544 / 55.9 | element 3, asphere |
| 8 | 14.2161 | 0.417 | air | asphere |
| 9 | -5.0322 | 0.515 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.74655 | 0.05 | air | asphere |
| 11 | 9.574 | 0.507 | 1.535 / 56.3 | element 5, asphere |
| 12 | 0.73894 | 0.6 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.203 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.702567 | -3.81991E-02 | 1.34996E-01 | -4.83029E-01 | 6.21826E-01 | -3.10456E-01 | -1.02488E-01 | 6.28554E-04 |
| 3 | -1 | -2.90601E-02 | -1.09782E-01 | 1.60527E-01 | -5.45986E-01 | 7.49167E-01 | -8.6114E-01 | 4.67258E-01 |
| 4 | -99 | -2.27976E-01 | 1.69501E-01 | -4.6561E-01 | 8.67244E-01 | -1.4975E+00 | 9.04231E-01 | 4.66018E-03 |
| 5 | -11.2918 | -1.75541E-01 | 2.15663E-01 | -3.39725E-01 | 2.02053E-01 | -4.34034E-02 | -5.12935E-02 | 2.93487E-02 |
| 7 | -90 | 1.04463E-01 | -2.90306E-01 | 2.02571E-01 | -2.1792E-02 | -8.47183E-02 | -1.33587E-02 | 3.16407E-02 |
| 8 | -1 | -2.06682E-01 | 4.51433E-01 | -7.90409E-01 | 5.21742E-01 | -3.53112E-03 | -1.95163E-01 | 8.0023E-02 |
| 9 | 2.75272 | -3.06863E-01 | 5.97863E-01 | -5.18581E-01 | 2.06405E-01 | -3.74158E-02 | -1.28197E-02 | 7.75127E-03 |
| 10 | -3.65416 | -2.15319E-01 | 2.3502E-01 | -2.6366E-02 | -3.77783E-02 | 6.61939E-03 | 4.49075E-04 | 7.33084E-04 |
| 11 | -1 | 1.4996E-02 | -8.32923E-02 | 4.87555E-02 | -1.36623E-02 | 3.29401E-03 | -9.80409E-04 | 1.44766E-04 |
| 12 | -4.59421 | -6.42424E-02 | 2.44421E-02 | -8.92987E-03 | 2.19155E-03 | -3.36898E-04 | 2.21205E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.75 | mm | 0.062 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.53 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
