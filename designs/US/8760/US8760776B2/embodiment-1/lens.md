# Miniature camera lens, 4 elements, 1.83 mm, f/2.45

- lens: US8760776B2/embodiment-1
- source: US8760776B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.83
- f_number: 2.45
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly having four lenses". It has 4 elements and 8 aspheric surfaces. The focal length is 1.83 mm
at f/2.45, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.103 | air | stop |
| 2 | 0.69798 | 0.296 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.7675 | 0.14 | air | asphere |
| 4 | -40 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.4956 | 0.17 | air | asphere |
| 6 | -1.77486 | 0.386 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.45164 | 0.148 | air | asphere |
| 8 | -48.997468 | 0.151 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.586883 | 0.3 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.265 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0230639 | 1.01255E-01 | 1.01268E+00 | -7.28074E-01 | 5.10972E+00 | 0 | 0 | 0 |
| 3 | -64.0089 | 1.36386E+00 | -1.23461E+01 | 8.7517E+01 | -2.99976E+02 | 0 | 0 | 0 |
| 4 | -10.375 | -8.37712E-01 | -6.39382E+00 | -1.62265E+01 | 5.19864E+02 | -2.33163E+03 | 0 | 0 |
| 5 | 50 | -2.17028E-01 | -4.5923E+00 | 1.1261E+01 | 0 | 0 | 0 | 0 |
| 6 | 1.03451 | 1.54049E-01 | 3.86754E+00 | 3.16653E+00 | -2.98162E+02 | 1.70372E+03 | -4.24391E+03 | 4.32651E+03 |
| 7 | -3.69369 | -8.79702E-01 | 5.6965E+00 | -8.45199E+00 | -3.67967E+00 | -1.12074E+01 | 1.10455E+02 | -1.24463E+02 |
| 8 | 1 | -4.32267E-02 | -1.52547E-01 | -1.89799E-02 | 6.04631E-01 | -6.2546E-01 | 2.27053E-01 | -2.71139E-02 |
| 9 | -7.69483 | -4.65002E-01 | 7.12124E-01 | -1.01281E+00 | 8.86982E-01 | -4.68277E-01 | 1.31208E-01 | -1.24908E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.93 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.06 | mm | 0.0405 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.01 | mm | 0.00808 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.06 | mm | 0.00848 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
