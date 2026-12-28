# Miniature camera lens, 5 elements, 3.81 mm, f/2.08

- lens: US8842375B1/embodiment-1
- source: US8842375B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.08
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.81 mm at f/2.08, with a half field of
38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.305 | air | stop |
| 2 | 1.556 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.055 | 0.353 | air | asphere |
| 4 | 3.757 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.049 | 0.147 | air | asphere |
| 6 | 17.295 | 0.527 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.151 | 0.258 | air | asphere |
| 8 | -1.095 | 0.35 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.579 | 0.169 | air | asphere |
| 10 | 2.081 | 1.014 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.6 | 0.421 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.645 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.8814 | 1.3502E-01 | -1.666E-02 | 9.1831E-03 | -2.5708E-02 | 7.8935E-02 | -5.4859E-02 | 0 |
| 3 | -1 | -1.0612E-02 | -1.4141E-02 | 1.056E-01 | -2.9967E-01 | 3.4546E-01 | -1.8784E-01 | 0 |
| 4 | -76.928 | -7.707E-02 | -2.1298E-01 | 5.6413E-02 | 2.0029E-01 | -3.6115E-01 | 1.4857E-01 | 0 |
| 5 | 2.3787 | -2.3682E-01 | 1.8532E-01 | -3.9618E-01 | 5.3705E-01 | -4.352E-01 | 1.3083E-01 | 0 |
| 6 | -11.528 | -3.3851E-02 | 4.7081E-02 | 1.1803E-01 | -1.3426E-01 | 3.5394E-02 | 0 | 0 |
| 7 | -3.3563 | -7.3936E-02 | -1.5302E-01 | 4.1866E-01 | -2.2857E-01 | 3.6293E-02 | 0 | 0 |
| 8 | -2.8781 | 2.1308E-02 | -6.4107E-01 | 1.5267E+00 | -1.3472E+00 | 5.4924E-01 | -8.7706E-02 | 0 |
| 9 | -6.9156 | -3.7635E-01 | 3.4173E-01 | -1.4788E-01 | 8.514E-02 | -3.6204E-02 | 5.4997E-03 | 0 |
| 10 | -13.117 | -3.5199E-01 | 2.6656E-01 | -1.5065E-01 | 5.32E-02 | -9.1133E-03 | 4.8276E-04 | 1.8836E-05 |
| 11 | -0.62396 | -2.264E-01 | 1.0259E-01 | -3.9474E-02 | 1.0208E-02 | -1.6942E-03 | 1.6086E-04 | -6.7564E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.34 | mm | 0.0347 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.52 | mm | 0.0602 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.55 | mm | 0.0284 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.84 | mm | 0.0627 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -48.68 | mm | 0.389 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
