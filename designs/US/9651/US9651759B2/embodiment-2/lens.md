# Miniature camera lens, 6 elements, 3.62 mm, f/2.3

- lens: US9651759B2/embodiment-2
- source: US9651759B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.3
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens system,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.62 mm at f/2.3, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.894 | 0.5 | 1.535 / 55.7 | element 1, asphere |
| 2 | -28.073 | 0.184 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 2.148 | 0.435 | 1.544 / 55.9 | element 2, asphere |
| 5 | 107.532 | 0.1 | air | asphere |
| 6 | 2.339 | 0.18 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.43 | 0.31 | air | asphere |
| 8 | 6.994 | 0.685 | 1.535 / 55.7 | element 4, asphere |
| 9 | -2.533 | 0.383 | air | asphere |
| 10 | -0.742 | 0.398 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.152 | 0.039 | air | asphere |
| 12 | 1.457 | 0.84 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.318 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.296 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -85.752 | -5.1192E-02 | 1.6728E-02 | -9.8534E-03 | 1.0658E-02 | -5.4528E-03 | 9.7489E-04 | 0 |
| 2 | 20 | -1.1959E-01 | 9.0932E-02 | -3.8656E-02 | 7.4377E-03 | 0 | 0 | 0 |
| 4 | -4.9562 | -4.9836E-02 | -6.3724E-02 | 1.2643E-01 | -1.4463E-01 | 0 | 0 | 0 |
| 5 | 20 | -1.3239E-01 | 7.0446E-02 | -6.3512E-02 | -6.2667E-02 | 5.774E-02 | -3.6405E-02 | 0 |
| 6 | -22.411 | -7.7837E-02 | 1.4401E-01 | -2.409E-02 | -1.1692E-01 | 4.9957E-02 | 7.8168E-03 | 0 |
| 7 | -8.0516 | 3.7444E-02 | -1.2653E-03 | 1.0769E-01 | -1.8716E-01 | 1.072E-01 | -2.2683E-02 | 0 |
| 8 | 17.849 | -4.5183E-02 | 4.7386E-03 | 6.2682E-03 | -2.6738E-02 | -1.4501E-02 | 6.419E-02 | -3.1162E-02 |
| 9 | 2.2441 | 2.6456E-02 | -5.612E-03 | 1.3092E-02 | 1.2086E-02 | -1.1219E-02 | 4.6114E-03 | 0 |
| 10 | -3.5095 | -6.2446E-02 | -2.3088E-02 | 1.2152E-01 | -4.4737E-02 | -6.5158E-03 | 3.1235E-03 | 3.1958E-04 |
| 11 | -0.75475 | 1.139E-01 | -4.3838E-02 | 2.2547E-02 | 1.0067E-02 | -2.9861E-03 | -2.5929E-03 | 7.5978E-04 |
| 12 | -9.2681 | -1.6262E-01 | 6.5272E-02 | -4.2753E-02 | 2.0539E-02 | -5.9317E-03 | 8.6375E-04 | -5.3654E-05 |
| 13 | -4.5579 | -7.6758E-02 | 2.8945E-02 | -1.0156E-02 | 2.4107E-03 | -3.8175E-04 | 3.4666E-05 | -1.3886E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 26.23 | mm | 0.21 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.02 | mm | 0.0322 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.23 | mm | 0.0498 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.56 | mm | 0.0285 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.25 | mm | 0.042 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 23.44 | mm | 0.188 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
