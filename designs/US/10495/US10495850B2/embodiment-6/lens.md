# Miniature camera lens, 6 elements, 5 mm, f/2.44

- lens: US10495850B2/embodiment-6
- source: US10495850B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.44
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The
focal length is 5 mm at f/2.44, with a half field of 35.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.344 | 0.6 | 1.673 / 32.2 | element 1 |
| 2 | 2.625 | 1.603 | air |  |
| 3 | 4.395 | 3 | 1.804 / 46.5 | element 2 |
| 4 | -11.61 | 0.049 | air |  |
| 5 | infinity | 0.04 | air | stop |
| 6 | 8.617 | 0.4 | 1.669 / 19.5 | element 3, asphere |
| 7 | 3.555 | 0.32 | air | asphere |
| 8 | -172.414 | 1.439 | 1.544 / 56 | element 4, asphere |
| 9 | -2.341 | 0.04 | air | asphere |
| 10 | 2.953 | 0.449 | 1.614 / 26 | element 5, asphere |
| 11 | 2.111 | 1.437 | air | asphere |
| 12 | 9.159 | 0.474 | 1.614 / 26 | element 6, asphere |
| 13 | 2.888 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.443 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | -2.7781 | -3.7247E-02 | 1.2094E-02 | -1.346E-03 | 0 | 0 | 0 | 0 |
| 7 | 0.54069 | -4.9669E-02 | 1.3444E-03 | 1.0146E-02 | 1.8124E-03 | -8.8089E-04 | 0 | 0 |
| 8 | 90 | -2.7609E-02 | 1.953E-02 | -5.2488E-02 | 4.6777E-02 | -1.089E-02 | 0 | 0 |
| 9 | -0.46613 | -1.6276E-02 | 4.9025E-03 | -3.3737E-03 | 6.3282E-04 | 1.3611E-04 | -2.7773E-06 | 0 |
| 10 | -13.303 | 1.5229E-02 | -3.2073E-02 | 1.6934E-02 | -6.0231E-03 | 1.2584E-03 | -1.214E-04 | 0 |
| 11 | -2.6021 | -1.1936E-02 | -6.2789E-03 | 4.4235E-03 | -1.4138E-03 | 2.5811E-04 | -2.6536E-05 | 1.1901E-06 |
| 12 | 1.1403 | -9.0634E-02 | 3.135E-02 | -9.0383E-03 | 2.0095E-03 | -2.6864E-04 | 1.8861E-05 | -5.3844E-07 |
| 13 | -10.629 | -5.4402E-02 | 1.7988E-02 | -5.0728E-03 | 9.6571E-04 | -1.148E-04 | 7.7486E-06 | -2.2239E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.47 | mm | 0.0918 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.33 | mm | 0.0346 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.35 | mm | 0.0748 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.35 | mm | 0.0348 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.12 | mm | 0.121 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.08 | mm | 0.0566 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
