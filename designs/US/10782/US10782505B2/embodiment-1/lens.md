# Miniature camera lens, 6 elements, 6.54 mm, f/2.44

- lens: US10782505B2/embodiment-1
- source: US10782505B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.54
- f_number: 2.44
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 6.54 mm at f/2.44, with a half field of 18.8 degrees.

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
- Half field: 18.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.583 | air | stop |
| 2 | 1.722 | 0.639 | 1.545 / 56 | element 1, asphere |
| 3 | 5.317 | 0.061 | air | asphere |
| 4 | 5.139 | 0.426 | 1.545 / 56 | element 2, asphere |
| 5 | 73.075 | 0.044 | air | asphere |
| 6 | 5.92 | 0.221 | 1.669 / 19.5 | element 3, asphere |
| 7 | 2.521 | 1.384 | air | asphere |
| 8 | -5.907 | 0.233 | 1.544 / 56 | element 4, asphere |
| 9 | 25.053 | 0.696 | air | asphere |
| 10 | -6.926 | 0.608 | 1.639 / 23.2 | element 5, asphere |
| 11 | -2.13 | 0.04 | air | asphere |
| 12 | -2.024 | 0.278 | 1.544 / 56 | element 6, asphere |
| 13 | -28.74 | 0.278 | air | asphere |
| 14 | infinity | 0.102 | 1.517 / 64.2 |  |
| 15 | infinity | 0.795 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.39167 | 5.3172E-03 | 1.1249E-03 | -2.8985E-03 | 3.6127E-03 | -1.581E-03 | 0 | 0 |
| 3 | -0.19502 | -1.8213E-04 | -1.7289E-04 | -6.2382E-05 | 4.4628E-05 | 0 | 0 | 0 |
| 4 | 0.1617 | 1.8138E-04 | 1.8089E-04 | 7.5868E-05 | -2.0755E-05 | 0 | 0 | 0 |
| 5 | 90 | -1.8491E-01 | 4.5454E-01 | -5.1764E-01 | 3.0953E-01 | -9.6918E-02 | 1.2553E-02 | 0 |
| 6 | -61.72 | -1.9086E-01 | 5.5173E-01 | -6.3093E-01 | 3.7753E-01 | -1.1486E-01 | 1.4912E-02 | 0 |
| 7 | -35.82 | 1.8736E-01 | -1.8729E-01 | 3.1704E-01 | -2.8617E-01 | 1.141E-01 | 0 | 0 |
| 8 | 2.6611 | 3.6353E-03 | -2.5404E-02 | 9.4959E-02 | -1.7075E-01 | 1.085E-01 | -2.8234E-02 | 0 |
| 9 | 67.33 | 5.0613E-02 | 7.5832E-03 | 4.4749E-02 | -6.8084E-02 | 3.1946E-02 | -5.3369E-03 | 0 |
| 10 | 17.632 | -1.6355E-02 | -1.1992E-03 | -1.324E-02 | 8.2745E-03 | 1.9445E-03 | -1.137E-03 | 0 |
| 11 | -0.35558 | 1.0582E-01 | -1.8018E-01 | 1.4083E-01 | -6.3791E-02 | 1.6901E-02 | -1.9389E-03 | 0 |
| 12 | -8.0952 | 1.5898E-02 | -1.3032E-01 | 1.4449E-01 | -7.127E-02 | 1.8794E-02 | -2.5836E-03 | 1.4597E-04 |
| 13 | -26.636 | -4.1711E-02 | 1.1326E-02 | 5.6157E-03 | -7.3422E-03 | 2.8534E-03 | -5.3028E-04 | 4.0414E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.54 | mm | 0.0262 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.13 | mm | 0.081 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.74 | mm | 0.0539 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.76 | mm | 0.0701 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.59 | mm | 0.0367 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
