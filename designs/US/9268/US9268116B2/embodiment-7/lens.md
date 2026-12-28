# Miniature camera lens, 6 elements, 3.89 mm, f/2.35

- lens: US9268116B2/embodiment-7
- source: US9268116B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.35
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.89 mm at f/2.35, with a
half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.629 | 0.532 | 1.544 / 55.9 | element 1, asphere |
| 2 | -284.603 | 0.004 | air | asphere |
| 3 | infinity | 0.084 | air | stop |
| 4 | -3.287 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | -13.305 | 0.124 | air | asphere |
| 6 | 2.505 | 0.23 | 1.608 / 25.7 | element 3, asphere |
| 7 | 2.017 | 0.23 | air | asphere |
| 8 | 48.314 | 0.475 | 1.544 / 55.9 | element 4, asphere |
| 9 | -4.43 | 0.327 | air | asphere |
| 10 | -2.154 | 0.405 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.081 | 0.26 | air | asphere |
| 12 | -4.585 | 0.762 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.605 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.1203 | 1.2003E-01 | -1.1027E-01 | 3.3905E-01 | -7.0628E-01 | 7.2577E-01 | -3.0663E-01 |
| 2 | -1 | -2.406E-02 | -9.5642E-03 | 1.4757E-01 | -5.9074E-01 | 8.1763E-01 | -4.1306E-01 |
| 4 | -0.39484 | 1.3436E-01 | -1.0248E-01 | 7.8859E-02 | -4.2379E-01 | 9.1797E-01 | -5.97E-01 |
| 5 | -14.487 | 6.285E-02 | -6.2185E-02 | -1.0307E-01 | 6.0874E-02 | 2.1129E-01 | -2.2504E-01 |
| 6 | 2.6113 | -3.3155E-01 | 6.1685E-02 | -3.4318E-01 | 3.6556E-01 | -1.2602E-01 | 0 |
| 7 | 2.0303 | -2.2892E-01 | -2.8056E-02 | 1.787E-02 | 2.4326E-02 | -2.1296E-02 | 3.2777E-03 |
| 8 | -5.7479 | -2.3851E-02 | -1.8087E-02 | 1.5569E-02 | -9.595E-06 | 1.3582E-03 | 7.3583E-04 |
| 9 | -30 | -5.858E-02 | -5.3311E-02 | -3.2257E-03 | 6.0107E-03 | 5.5415E-03 | 5.2224E-03 |
| 10 | -0.98667 | 1.229E-01 | 6.4133E-03 | -1.4877E-01 | 1.2894E-01 | -6.3052E-02 | 1.2793E-02 |
| 11 | -4.0221 | -4.9966E-02 | 1.6642E-01 | -1.1134E-01 | 3.199E-02 | -4.485E-03 | 4.1152E-04 |
| 12 | -0.43046 | -6.0971E-02 | -2.4059E-02 | 2.7297E-02 | -7.462E-03 | 8.325E-04 | 8.0095E-07 |
| 13 | -9.6995 | -6.1862E-02 | 2.1181E-02 | -6.8845E-03 | 1.4328E-03 | -1.8456E-04 | 1.0545E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.89 | mm | 0.0551 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.71 | mm | 0.166 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.48 | mm | 0.0598 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.52 | mm | 0.0282 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.15 | mm | 0.0172 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
