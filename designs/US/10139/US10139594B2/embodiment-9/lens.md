# Miniature camera lens, 4 elements, 8.79 mm, f/2.88

- lens: US10139594B2/embodiment-9
- source: US10139594B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.79
- f_number: 2.88
- half_field_deg: 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 8.79 mm at f/2.88, with a half field of 17.6 degrees.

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
- Half field: 17.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.475 | air | stop |
| 2 | 2.462 | 0.937 | 1.515 / 56.5 | element 1, asphere |
| 3 | 20.303 | 0.302 | air | asphere |
| 4 | -11.608 | 2.246 | 1.66 / 20.4 | element 2, asphere |
| 5 | -25.574 | 1.111 | air | asphere |
| 6 | -32.258 | 1.304 | 1.66 / 20.4 | element 3, asphere |
| 7 | 8.46 | 0.409 | air | asphere |
| 8 | -2.256 | 0.489 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.395 | 1.337 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.081992 | -4.6898E-03 | 8.8565E-03 | -1.7589E-02 | 1.6552E-02 | -8.6189E-03 | 2.291E-03 | -2.4311E-04 |
| 3 | 90 | -2.2914E-03 | -3.4173E-03 | 2.6826E-03 | -1.4665E-03 | 4.0627E-04 | 4.1706E-06 | 0 |
| 4 | 25.578 | 2.8569E-03 | 3.2104E-05 | 1.1436E-03 | -2.9878E-04 | 1.3339E-04 | 1.0371E-05 | 0 |
| 5 | -87.543 | 3.8912E-05 | 3.4027E-03 | 1.2358E-03 | -8.6424E-04 | 4.4316E-04 | 0 | 0 |
| 6 | -25.339 | -5.4143E-02 | 5.8134E-03 | -6.4431E-03 | 2.8719E-03 | -6.8638E-04 | 1.5741E-04 | 0 |
| 7 | 15.301 | -6.0369E-02 | 1.7812E-02 | -6.0686E-03 | 1.1862E-03 | -1.0221E-04 | 5.1608E-06 | 0 |
| 8 | -1.0934 | -7.3738E-03 | 4.1809E-02 | -1.0889E-02 | -1.6114E-03 | 1.2653E-03 | -2.1452E-04 | 1.2082E-05 |
| 9 | -1.3279 | 7.9063E-03 | 1.8529E-02 | -2.2054E-03 | -1.3204E-03 | 4.052E-04 | -3.8548E-05 | 1.0908E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.79 | mm | 0.0352 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.35 | mm | 0.0428 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -34.41 | mm | 0.275 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.03 | mm | 0.0802 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 296.35 | mm | 2.37 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
