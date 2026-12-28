# Miniature camera lens, 5 elements, 3.82 mm, f/2.55

- lens: US9091801B2/embodiment-1
- source: US9091801B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 2.55
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.82 mm at f/2.55, with a half field
of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 1.857 | 0.528 | 1.544 / 55.9 | element 1, asphere |
| 3 | -9.706 | 0.06 | air | asphere |
| 4 | -2.539 | 0.399 | 1.583 / 30.2 | element 2, asphere |
| 5 | -2.253 | 0.1 | air | asphere |
| 6 | 3.166 | 0.265 | 1.65 / 21.4 | element 3, asphere |
| 7 | 1.67 | 0.518 | air | asphere |
| 8 | 8.634 | 0.567 | 1.53 / 55.8 | element 4, asphere |
| 9 | 6.045 | 0.304 | air | asphere |
| 10 | 2.25 | 0.846 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.655 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.0246 | -1.9827E-02 | 1.4052E-03 | -3.4011E-01 | 4.488E-01 | -3.3542E-01 | -7.8802E-02 |
| 3 | -1 | -3.4712E-01 | 1.3032E-01 | 1.0407E+00 | -2.6311E+00 | 1.8683E+00 | -2.067E-01 |
| 4 | 6.5958 | -9.3802E-02 | 5.384E-01 | 2.3407E-01 | -1.6947E+00 | 1.3857E+00 | 0 |
| 5 | -6.5807 | 2.1652E-01 | -6.9872E-03 | -3.7677E-01 | 1.9671E-01 | -4.2291E-02 | 0 |
| 6 | -1 | 3.3947E-02 | -6.7734E-02 | -2.6786E-01 | 4.0194E-01 | -2.5386E-01 | 0 |
| 7 | -6.3823 | 1.3713E-02 | 5.6619E-02 | -1.1087E-01 | -1.4047E-02 | 1.5838E-01 | -8.2604E-02 |
| 8 | -1 | -2.1767E-02 | 2.5524E-02 | -7.399E-02 | 6.5783E-02 | -3.6985E-02 | 8.8002E-03 |
| 9 | -10 | -1.4164E-01 | 1.1626E-01 | -5.1717E-02 | 9.258E-03 | 6.1947E-04 | -3.3838E-04 |
| 10 | -0.58973 | -2.6532E-01 | 4.5104E-02 | 1.4261E-02 | -4.0166E-03 | -1.2517E-04 | 5.7627E-05 |
| 11 | -0.80076 | -1.7669E-01 | 5.7785E-02 | -1.7371E-02 | 3.4365E-03 | -3.9952E-04 | 2.0098E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 22.62 | mm | 0.181 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.84 | mm | 0.0467 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -41.17 | mm | 0.329 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -23.15 | mm | 0.185 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
