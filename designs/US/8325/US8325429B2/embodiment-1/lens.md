# Miniature camera lens, 5 elements, 3.73 mm, f/2.27

- lens: US8325429B2/embodiment-1
- source: US8325429B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.27
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.73 mm at f/2.27, with a
half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.19 | air | stop |
| 2 | 1.69294 | 0.532 | 1.544 / 55.9 | element 1, asphere |
| 3 | -60.4717 | 0.047 | air | asphere |
| 4 | 8.9495 | 0.282 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.62314 | 0.442 | air | asphere |
| 6 | 58.0846 | 0.339 | 1.634 / 23.8 | element 3, asphere |
| 7 | 12.2217 | 0.131 | air | asphere |
| 8 | -3.552 | 0.935 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.71707 | 0.235 | air | asphere |
| 10 | -3.9421 | 0.301 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.09184 | 0.7 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.682 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -8.10665 | 1.91928E-01 | -2.01628E-01 | 1.31541E-01 | -1.43715E-02 | -7.72332E-02 | -1.73849E-02 |
| 3 | 90 | -3.26738E-02 | 6.56168E-03 | -1.68746E-01 | 3.32806E-01 | -3.65876E-01 | 1.01183E-01 |
| 4 | 64.858 | -2.12839E-02 | 2.17279E-02 | 2.06424E-01 | -6.78007E-01 | 7.71699E-01 | -3.11666E-01 |
| 5 | 4.57514 | -2.22541E-02 | 3.33441E-02 | 1.19447E-01 | -3.39959E-01 | 3.08811E-01 | -9.18589E-02 |
| 6 | -77.0066 | -1.38774E-01 | -2.00667E-01 | 2.84994E-01 | -2.0106E-01 | 7.19074E-02 | 0 |
| 7 | 44.5761 | -6.97096E-02 | -1.29208E-01 | 1.23307E-01 | -4.29266E-02 | 1.00218E-02 | 0 |
| 8 | 5.13714 | -1.30036E-02 | 9.63682E-02 | -1.70331E-01 | 1.95467E-01 | -9.62172E-02 | 1.77806E-02 |
| 9 | -3.14668 | -1.59097E-01 | 1.18024E-01 | -8.03592E-02 | 4.5189E-02 | -9.64788E-03 | 4.43635E-04 |
| 10 | -90 | -2.23063E-02 | -1.9596E-02 | 8.87509E-03 | -5.18297E-04 | -1.22345E-04 | 1.07831E-05 |
| 11 | -9.45096 | -5.46264E-02 | 1.36969E-02 | -3.91174E-03 | 9.21213E-04 | -1.34266E-04 | 8.9155E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.96 | mm | 0.0477 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -24.48 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.54 | mm | 0.0123 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
