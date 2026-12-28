# Miniature camera lens, 6 elements, 3.69 mm, f/1.95

- lens: US9429737B2/embodiment-4
- source: US9429737B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.69
- f_number: 1.95
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.69 mm at f/1.95, with a half field
of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.996 | 0.579 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.971 | 0.111 | air | asphere |
| 3 | infinity | -0.037 | air | stop |
| 4 | 1.352 | 0.249 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.279 | 0.261 | air | asphere |
| 6 | 9.769 | 0.656 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.852 | 0.207 | air | asphere |
| 8 | -1.182 | 0.306 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.409 | 0.05 | air | asphere |
| 10 | 1.56 | 0.27 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.915 | 0.512 | air | asphere |
| 12 | 1.817 | 0.512 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.265 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.536 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.962 | 2.7827E-02 | 1.0935E-02 | 5.1713E-02 | -6.4009E-02 | 3.661E-02 | 0 | 0 |
| 2 | 2.9999 | -4.9274E-01 | 1.3943E+00 | -2.2434E+00 | 2.0051E+00 | -7.4979E-01 | 0 | 0 |
| 4 | -1.2543 | -6.5988E-01 | 1.3369E+00 | -2.0135E+00 | 1.7146E+00 | -6.8999E-01 | 0 | 0 |
| 5 | -2.6495 | -2.1027E-01 | 2.5087E-01 | -8.049E-03 | -4.8545E-01 | 5.2367E-01 | -2.0727E-01 | 0 |
| 6 | 1.4592 | -5.2362E-02 | 5.7876E-02 | -2.2714E-01 | 4.3802E-01 | -5.2928E-01 | 1.8048E-01 | 0 |
| 7 | -0.46322 | -1.209E-01 | -7.0862E-02 | 1.4569E-01 | -1.2946E-01 | 1.7731E-02 | 9.318E-03 | 0 |
| 8 | -4.2575 | -2.1893E-01 | -2.0145E-02 | 5.7779E-01 | -7.6911E-01 | 4.8783E-01 | -1.2392E-01 | 0 |
| 9 | 0.42341 | -2.8205E-01 | 3.7633E-01 | -2.2549E-01 | 1.0427E-01 | -2.5272E-02 | 2.0197E-03 | 0 |
| 10 | -9.999 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 2.9639 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -10 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -4.0484 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.0148 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.24 | mm | 0.0739 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 109.36 | mm | 0.875 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.13 | mm | 0.033 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.58 | mm | 0.0366 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.35 | mm | 0.0908 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 111.783): very weak meniscus element (printed 109.36,
  calc 111.78); rounded table values.
