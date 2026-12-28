# Miniature camera lens, 5 elements, 4.18 mm, f/2.8

- lens: US8305697B1/embodiment-8
- source: US8305697B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.18
- f_number: 2.8
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.18 mm at f/2.8, with a
half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.55322 | 0.577 | 1.535 / 56.3 | element 1, asphere |
| 2 | -41.399 | 0.043 | air | asphere |
| 3 | infinity | 0.077 | air | stop |
| 4 | 17.1822 | 0.26 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.0421 | 0.607 | air | asphere |
| 6 | -6.1324 | 0.546 | 1.583 / 30.2 | element 3, asphere |
| 7 | -49.7963 | 0.246 | air | asphere |
| 8 | -4.0952 | 0.78 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.85655 | 0.301 | air | asphere |
| 10 | -3.1735 | 0.37 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.47994 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.279 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.68999 | 1.84603E-01 | -1.36607E-01 | 1.09162E-01 | -7.48311E-02 | 1.7474E-02 | -1.19975E-02 |
| 2 | -50 | -2.78229E-02 | 3.52353E-02 | -7.98148E-02 | 1.51195E-01 | -2.84792E-01 | 1.96957E-01 |
| 4 | -90 | -3.34747E-02 | 1.2499E-01 | -5.37597E-02 | -8.08849E-02 | 1.88871E-01 | -1.08148E-01 |
| 5 | -4.15231 | 5.6184E-03 | 1.47884E-01 | -1.86419E-01 | 3.78728E-01 | -4.25975E-01 | 2.39118E-01 |
| 6 | -50 | -1.70141E-01 | -6.24383E-02 | 1.11069E-01 | -8.95226E-02 | 3.26423E-02 | 0 |
| 7 | -38.5963 | -9.98428E-02 | -4.48656E-02 | 6.74573E-02 | -3.5341E-02 | 9.52336E-03 | 0 |
| 8 | 6.74256 | -9.30857E-02 | 1.41683E-01 | -1.55451E-01 | 1.32393E-01 | -6.5325E-02 | 1.32369E-02 |
| 9 | -2.91071 | -1.16608E-01 | 1.2435E-01 | -6.96495E-02 | 3.04712E-02 | -1.05552E-02 | 1.67004E-03 |
| 10 | -1.16996 | 1.04959E-01 | -5.17874E-02 | 1.00689E-02 | -4.33592E-04 | -8.68353E-05 | 8.30635E-06 |
| 11 | -11.0413 | -2.71076E-02 | 8.67039E-03 | -4.07081E-03 | 8.67599E-04 | -9.10008E-05 | 3.95623E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.18 | mm | 0.0167 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.73 | mm | 0.0458 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.04 | mm | 0.0963 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.84 | mm | 0.0147 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
