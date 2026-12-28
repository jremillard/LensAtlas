# Miniature camera lens, 6 elements, 3.99 mm, f/2.03

- lens: US10156702B2/embodiment-7
- source: US10156702B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.99
- f_number: 2.03
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
3.99 mm at f/2.03, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.191 | air | stop |
| 2 | 1.992 | 0.452 | 1.545 / 56 | element 1, asphere |
| 3 | 15.856 | 0.062 | air | asphere |
| 4 | 5.29 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.039 | 0.352 | air | asphere |
| 6 | infinity | -0.17 | air |  |
| 7 | 2.972 | 0.517 | 1.544 / 55.9 | element 3, asphere |
| 8 | 5.879 | 0.279 | air | asphere |
| 9 | 7.13 | 0.321 | 1.544 / 55.9 | element 4, asphere |
| 10 | 90.783 | 0.33 | air | asphere |
| 11 | 2.613 | 0.367 | 1.544 / 55.9 | element 5, asphere |
| 12 | 2.237 | 0.407 | air | asphere |
| 13 | 1.526 | 0.639 | 1.544 / 55.9 | element 6, asphere |
| 14 | 1.274 | 0.6 | air | asphere |
| 15 | infinity | 0.175 | 1.517 / 64.2 |  |
| 16 | infinity | 0.402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5815 | 6.7121E-04 | -2.0779E-02 | -6.9224E-03 | -2.402E-02 | 1.2136E-02 | -5.0837E-03 | 0 |
| 3 | -90 | -2.3484E-02 | 9.8106E-03 | -1.2261E-01 | 1.1771E-01 | -5.0355E-02 | 5.5903E-03 | 0 |
| 4 | 14.995 | -5.0616E-02 | 1.513E-01 | -3.1319E-01 | 3.2277E-01 | -1.5225E-01 | 2.3018E-02 | 0 |
| 5 | -1.1108 | -5.5338E-02 | 2.1224E-01 | -3.7912E-01 | 4.1627E-01 | -2.2898E-01 | 4.596E-02 | 0 |
| 7 | 4.2005 | -8.6499E-02 | 1.3853E-01 | -3.3087E-01 | 4.6206E-01 | -3.9078E-01 | 1.9065E-01 | -4.0859E-02 |
| 8 | 5.1051 | -4.3863E-02 | -5.8258E-02 | 1.9916E-01 | -3.9662E-01 | 3.7893E-01 | -1.8998E-01 | 3.9789E-02 |
| 9 | -1 | -3.8684E-03 | -2.2627E-01 | 4.2583E-01 | -4.7775E-01 | 2.698E-01 | -7.8907E-02 | 8.8534E-03 |
| 10 | -1 | 5.9922E-02 | -3.8995E-01 | 5.9033E-01 | -4.9475E-01 | 2.099E-01 | -3.3706E-02 | 0 |
| 11 | 0.89856 | 9.9239E-02 | -2.6762E-01 | 2.4936E-01 | -1.6224E-01 | 6.0459E-02 | -1.1456E-02 | 8.6238E-04 |
| 12 | -0.16057 | -2.5835E-02 | 1.1224E-02 | -3.6194E-02 | 2.1498E-02 | -5.7611E-03 | 7.515E-04 | -3.9169E-05 |
| 13 | -4.4483 | -1.6928E-01 | 3.4337E-02 | 5.8449E-03 | -2.2154E-03 | -2.632E-05 | 5.9862E-05 | -4.882E-06 |
| 14 | -3.3463 | -1.2111E-01 | 3.874E-02 | -7.4667E-03 | -1.9522E-06 | 2.8683E-04 | -4.6848E-05 | 2.3937E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.99 | mm | 0.016 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.14 | mm | 0.0331 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.35 | mm | 0.0428 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.4 | mm | 0.0832 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.21 | mm | 0.114 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -43.44 | mm | 0.348 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -129 | mm | 1.03 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated -133.051): very weak element; 3-decimal rounding of
  radii and thickness spans f = -127 to -140.
