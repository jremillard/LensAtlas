# Miniature camera lens, 5 elements, 3.83 mm, f/2.8

- lens: US8305697B1/embodiment-7
- source: US8305697B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.8
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.83 mm at f/2.8, with a
half field of 35.8 degrees.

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
| 1 | 1.81818 | 0.691 | 1.514 / 56.8 | element 1, asphere |
| 2 | 14.2857 | 0.1 | air | asphere |
| 3 | 20.089 | 0.26 | 1.633 / 23.4 | element 2, asphere |
| 4 | 6.8957 | 0.093 | air | asphere |
| 5 | infinity | 0.473 | air | stop |
| 6 | -6.2943 | 0.494 | 1.633 / 23.4 | element 3, asphere |
| 7 | 15.0217 | 0.174 | air | asphere |
| 8 | -4.4379 | 1.083 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.69753 | 0.295 | air | asphere |
| 10 | -5.0297 | 0.34 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.0596 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.05016 | 1.355E-01 | -8.87502E-02 | 1.05579E-01 | -1.00174E-01 | 4.96425E-02 | -1.22257E-02 |
| 2 | -50 | -2.5326E-02 | 2.67905E-02 | -1.16821E-01 | 1.91158E-01 | -1.32973E-01 | 3.11196E-02 |
| 3 | 0.00000000000000614514 | -4.81189E-02 | 3.18494E-02 | 1.20602E-01 | -2.36084E-01 | 3.48739E-01 | -2.15547E-01 |
| 4 | -0.0000000000000000877373 | -3.09185E-02 | 7.96672E-02 | -8.21582E-02 | 5.70076E-01 | -8.58411E-01 | 2.39117E-01 |
| 6 | -50 | -1.84501E-01 | -1.08899E-01 | 1.50024E-01 | -6.43248E-02 | 3.07036E-02 | 0 |
| 7 | -50 | -9.84058E-02 | -3.05175E-02 | 6.38183E-02 | -3.67541E-02 | 9.13283E-03 | 0 |
| 8 | 9.60661 | -1.17812E-01 | 1.56502E-01 | -1.52823E-01 | 1.34191E-01 | -6.47746E-02 | 1.39438E-02 |
| 9 | -2.61801 | -1.71828E-01 | 1.01823E-01 | -6.76835E-02 | 3.35572E-02 | -9.46845E-03 | 1.81758E-03 |
| 10 | -0.903408 | 9.20775E-02 | -4.93443E-02 | 1.01952E-02 | -4.59717E-04 | -9.30588E-05 | 8.5047E-06 |
| 11 | -8.89204 | -1.47062E-02 | 3.81662E-03 | -3.55635E-03 | 9.24582E-04 | -9.24875E-05 | 2.96692E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.72 | mm | 0.134 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.95 | mm | 0.0556 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.41 | mm | 0.0113 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.58 | mm | 0.0126 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
