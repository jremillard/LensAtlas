# Miniature camera lens, 5 elements, 5.39 mm, f/2.82

- lens: US9581789B2/embodiment-9
- source: US9581789B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.39
- f_number: 2.82
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.39 mm at f/2.82, with a half field of 22.5 degrees.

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
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.398 | 0.729 | 1.544 / 55.9 | element 1, asphere |
| 2 | -11.374 | -0.034 | air | asphere |
| 3 | infinity | 0.084 | air | stop |
| 4 | -13.137 | 0.3 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.805 | 0.435 | air | asphere |
| 6 | 61.197 | 0.35 | 1.639 / 23.5 | element 3, asphere |
| 7 | -9.25 | 0.096 | air | asphere |
| 8 | -25.691 | 0.35 | 1.544 / 55.9 | element 4, asphere |
| 9 | 6.847 | 1.205 | air | asphere |
| 10 | -2.826 | 0.471 | 1.535 / 55.7 | element 5, asphere |
| 11 | -12.041 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.494 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.6187 | 2.4927E-01 | -2.3306E-01 | 2.5288E-01 | -2.153E-01 | 1.0315E-01 | -5.3022E-02 |
| 2 | 10.013 | -1.9672E-01 | 8.1586E-01 | -1.7076E+00 | 1.7882E+00 | -9.9628E-01 | 2.3004E-01 |
| 4 | 69.603 | -2.3111E-01 | 1.2256E+00 | -2.7139E+00 | 3.3943E+00 | -2.2632E+00 | 6.5698E-01 |
| 5 | 8.6872 | -1.1715E-01 | 5.5172E-01 | -1.1053E+00 | 1.2425E+00 | -3.2075E-01 | -1.6104E-01 |
| 6 | -24.36 | -1.3244E-01 | 2.4396E-01 | -6.4785E-01 | 1.332E+00 | -7.3696E-01 | 0 |
| 7 | 80.367 | -2.8444E-01 | 4.1139E-01 | -8.6588E-01 | 2.0179E+00 | -1.1727E+00 | 0 |
| 8 | 10.918 | -3.5567E-01 | 4.2007E-01 | -1.171E+00 | 3.7082E+00 | -4.1488E+00 | 1.5364E+00 |
| 9 | -8.3513 | -3.7359E-02 | 5.5524E-02 | -7.1449E-03 | 2.425E-01 | -3.3161E-01 | 1.1961E-01 |
| 10 | 1.3784 | -1.0085E-01 | 1.139E-01 | -1.4142E-01 | 1.0234E-01 | -3.1498E-02 | 3.5206E-03 |
| 11 | -75.487 | -1.1199E-01 | 7.4741E-02 | -6.3162E-02 | 3.0262E-02 | -7.5352E-03 | 7.8482E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.39 | mm | 0.0216 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.59 | mm | 0.0287 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.6 | mm | 0.101 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.9 | mm | 0.0792 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.03 | mm | 0.0562 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
