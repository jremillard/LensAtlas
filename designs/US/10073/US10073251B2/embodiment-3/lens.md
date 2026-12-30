# Miniature camera lens, 6 elements, 4.41 mm, f/2

- lens: US10073251B2/embodiment-3
- source: US10073251B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.41
- f_number: 2
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.41 mm at f/2, with a half field of 35.8 degrees.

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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.885 | 0.761 | 1.544 / 55.9 | element 1, asphere |
| 2 | 26.37 | 0.034 | air | asphere |
| 3 | 316.487 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 4 | 11.215 | 0.2 | air | asphere |
| 5 | infinity | 0.461 | air | stop |
| 6 | 5.799 | 0.245 | 1.66 / 20.4 | element 3, asphere |
| 7 | 4.203 | 0.267 | air | asphere |
| 8 | -3.924 | 0.302 | 1.639 / 23.5 | element 4, asphere |
| 9 | -5.009 | 0.088 | air | asphere |
| 10 | 1.442 | 0.321 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.851 | 0.573 | air | asphere |
| 12 | 4.384 | 0.542 | 1.515 / 56.5 | element 6, asphere |
| 13 | 1.844 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.47444 | -1.2016E-02 | 3.6421E-02 | -8.4664E-02 | 8.6548E-02 | -4.7134E-02 | 9.334E-03 | 0 |
| 2 | -57.676 | -2.904E-01 | 5.5183E-01 | -5.8352E-01 | 3.4764E-01 | -1.1272E-01 | 1.5899E-02 | 0 |
| 3 | -8.7432 | -3.0731E-01 | 6.5169E-01 | -7.2052E-01 | 4.5189E-01 | -1.5068E-01 | 2.1963E-02 | 0 |
| 4 | -13.161 | -9.8478E-02 | 1.9477E-01 | -2.2763E-01 | 1.2755E-01 | -2.6565E-02 | 0 | 0 |
| 6 | 11.664 | -1.7574E-01 | -2.3382E-02 | 2.6829E-02 | 2.4435E-02 | 0 | 0 | 0 |
| 7 | 2.3245 | -1.1801E-01 | -7.994E-02 | 9.2615E-02 | -8.0446E-02 | 5.0805E-02 | 0 | 0 |
| 8 | -10.362 | 1.772E-01 | -1.9197E-01 | 1.1731E-01 | -1.0619E-01 | 3.8757E-02 | 0 | 0 |
| 9 | -4.1494 | -3.2251E-02 | 1.1003E-01 | -8.528E-02 | -3.6002E-03 | 2.0821E-02 | -4.9721E-03 | 0 |
| 10 | -7.8456 | 3.6103E-03 | -1.2189E-01 | 9.4385E-02 | -6.7215E-02 | 2.5649E-02 | -3.4205E-03 | 0 |
| 11 | -1.1923 | -9.2687E-02 | -1.6031E-04 | -1.1038E-02 | 1.0638E-02 | -3.4537E-03 | 4.4569E-04 | -1.6455E-05 |
| 12 | 0 | -2.6358E-01 | 1.4129E-01 | -4.6623E-02 | 1.3389E-02 | -3.2976E-03 | 4.8175E-04 | -2.8149E-05 |
| 13 | -7.8018 | -1.3642E-01 | 6.4517E-02 | -2.4513E-02 | 5.9165E-03 | -7.2145E-04 | 2.5779E-05 | 1.0844E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.41 | mm | 0.0176 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.62 | mm | 0.141 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -24.64 | mm | 0.197 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -31.82 | mm | 0.255 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.42 | mm | 0.0754 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.67 | mm | 0.0534 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A16 of surfaces 10, 11 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
