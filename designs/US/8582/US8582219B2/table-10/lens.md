# Miniature camera lens, 3 elements, 3.92 mm, f/2.15

- lens: US8582219B2/table-10
- source: US8582219B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2.15
- half_field_deg: 31.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
capture". It has 3 elements and 6 aspheric surfaces. The focal length is 3.92 mm at f/2.15, with a
half field of 31.3 degrees.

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
- Half field: 31.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.194 | air | stop |
| 2 | -116.144 | 1.124 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.60647 | 0.859 | air | asphere |
| 4 | -0.64933 | 0.501 | 1.632 / 23.4 | element 2, asphere |
| 5 | -1.20478 | 0.054 | air | asphere |
| 6 | 1.76645 | 1.446 | 1.514 / 56.8 | element 3, asphere |
| 7 | 4.7906 | 1 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.883 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -7.77668E-02 | -2.97839E-02 | -3.74519E-02 | 4.12467E-02 | -4.59866E-02 | 1.1672E-02 | 0 |
| 3 | -0.451379 | -4.75341E-02 | 1.05719E-02 | -1.2592E-02 | 5.17823E-03 | 1.11498E-03 | -3.63634E-03 | 1.10122E-03 |
| 4 | -1.9185 | 7.14087E-02 | 3.55338E-02 | -2.01673E-02 | 4.99003E-03 | -5.95534E-04 | 2.60398E-05 | -2.83506E-07 |
| 5 | -3.74258 | 1.2212E-02 | 3.76926E-02 | -1.00069E-02 | -2.6716E-03 | 2.0317E-03 | -2.87422E-04 | 3.27554E-07 |
| 6 | -3.8563 | -3.08542E-03 | 3.73071E-03 | -1.17415E-03 | 8.53846E-05 | -9.02579E-05 | 3.76247E-05 | -4.35877E-06 |
| 7 | 1.1739 | 8.63311E-03 | 1.33702E-03 | -1.62321E-03 | -8.88797E-05 | 1.65016E-04 | -3.54292E-05 | 2.51752E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.69 | mm | 0.0375 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
