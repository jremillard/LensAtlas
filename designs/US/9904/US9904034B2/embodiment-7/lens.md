# Miniature camera lens, 4 elements, 2.57 mm, f/2.45

- lens: US9904034B2/embodiment-7
- source: US9904034B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.57
- f_number: 2.45
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 2.57 mm at f/2.45, with a half field of 36.2 degrees.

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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.147 | 0.293 | 1.544 / 56 | element 1, asphere |
| 2 | 4.726 | 0.116 | air | asphere |
| 3 | infinity | 0.28 | air | stop |
| 4 | -1.503 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | -2.968 | 0.42 | air | asphere |
| 6 | -4.746 | 0.526 | 1.544 / 56 | element 3, asphere |
| 7 | -0.884 | 0.1 | air | asphere |
| 8 | 6.938 | 0.7 | 1.544 / 56 | element 4, asphere |
| 9 | 1.038 | 0.486 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.208 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.081932 | 9.1854E-02 | 2.2474E-01 | -3.8994E-01 | 1.9157E+00 | -1.5101E+00 | 0 | 0 |
| 2 | -34.653 | 1.435E-01 | -1.4289E-01 | 1.1984E+00 | -3.4524E+00 | 2.8676E+00 | 0 | 0 |
| 4 | -2.969 | -1.0772E-01 | -7.8748E-01 | 2.0093E+00 | -9.0572E+00 | 8.3066E+00 | 0 | 0 |
| 5 | -33.321 | -6.4649E-03 | -2.1462E-01 | 6.336E-02 | -4.9418E-01 | -4.1936E-01 | 1.8202E+00 | 0 |
| 6 | -10.735 | 1.1343E-01 | -2.5192E-01 | 1.7595E-01 | -8.3226E-02 | 7.2736E-02 | -1.0127E-01 | 0 |
| 7 | -1.9278 | 8.1966E-02 | -3.3251E-01 | 4.5144E-01 | -3.2474E-01 | 1.7358E-01 | -3.8369E-03 | -2.7564E-02 |
| 8 | -72.351 | -8.3585E-02 | -1.2619E-01 | 2.6188E-01 | -1.6959E-01 | 5.485E-02 | -9.0373E-03 | 6.0588E-04 |
| 9 | -5.3958 | -1.1417E-01 | 6.9541E-02 | -4.7923E-02 | 2.3733E-02 | -8.4327E-03 | 1.8826E-03 | -1.7742E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.57 | mm | 0.0103 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.92 | mm | 0.0394 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
