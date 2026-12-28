# Miniature camera lens, 8 elements, 3.64 mm, f/1.52

- lens: US10444471B2/embodiment-8
- source: US10444471B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 1.52
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image system lens assembly,
image capturing unit and electronic device". It has 8 elements and 14 aspheric surfaces. The focal
length is 3.64 mm at f/1.52, with a half field of 40.5 degrees.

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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.544 | air | stop |
| 2 | 1.612 | 0.677 | 1.545 / 56.1 | element 1, asphere |
| 3 | 3.556 | 0.118 | air | asphere |
| 4 | 1.964 | 0.149 | 1.669 / 19.5 | element 2, asphere |
| 5 | 1.885 | 0.184 | air | asphere |
| 6 | infinity | 0.113 | air |  |
| 7 | 11.665 | 0.543 | 1.559 / 40.4 | element 3, asphere |
| 8 | -2.219 | 0.013 | 1.485 / 53.2 | element 4, asphere |
| 9 | -4.528 | 0.275 | 1.669 / 19.5 | element 5, asphere |
| 10 | 17.097 | 0.262 | air | asphere |
| 11 | 4.699 | 0.312 | 1.669 / 19.5 | element 6, asphere |
| 12 | 2.107 | 0.08 | air | asphere |
| 13 | 2.385 | 0.503 | 1.639 / 23.5 | element 7, asphere |
| 14 | -2.176 | 0.287 | air | asphere |
| 15 | -226.627 | 0.276 | 1.584 / 28.2 | element 8, asphere |
| 16 | 1.179 | 0.4 | air | asphere |
| 17 | infinity | 0.08 | 1.517 / 64.2 |  |
| 18 | infinity | 0.299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6181 | 8.4019E-03 | 4.1504E-02 | -4.2061E-02 | 2.1521E-02 | 3.1476E-03 | -3.0345E-03 | 0 |
| 3 | -16.993 | -1.1332E-01 | 2.6103E-01 | -4.2369E-01 | 4.6701E-01 | -2.7774E-01 | 6.5232E-02 | 0 |
| 4 | -5.0545 | -2.8179E-01 | 1.9979E-01 | -1.9298E-02 | 7.2934E-02 | -1.5879E-01 | 7.0531E-02 | 0 |
| 5 | -8.0358 | -1.2949E-01 | -1.2124E-02 | 2.0103E-01 | -4.0085E-02 | -1.8123E-01 | 1.0074E-01 | 0 |
| 7 | 71.161 | -5.1764E-02 | -1.524E-02 | -1.601E-01 | 3.8492E-01 | -3.9107E-01 | 1.3451E-01 | 0 |
| 8 | -2.0854 | -5.9816E-01 | 2.0787E+00 | -3.9683E+00 | 5.0114E+00 | -3.6527E+00 | 1.0513E+00 | 0 |
| 9 | 16.274 | -3.8837E-01 | 4.9556E-01 | 1.3043E-01 | -1.1128E+00 | 1.5397E+00 | -1.0747E+00 | 2.9861E-01 |
| 10 | 0 | -1.4914E-01 | 1.9448E-01 | -3.3447E-01 | 3.4183E-01 | -1.9182E-01 | 4.4813E-02 | 0 |
| 11 | 5.0428 | -2.9104E-01 | 5.2982E-01 | -7.664E-01 | 6.2931E-01 | -3.0311E-01 | 7.5575E-02 | -7.1192E-03 |
| 12 | -9.6634 | -3.7609E-01 | 4.9556E-01 | -5.7399E-01 | 3.8057E-01 | -1.3586E-01 | 2.5059E-02 | -1.9029E-03 |
| 13 | -0.017457 | -6.0236E-02 | -1.5744E-01 | 3.5163E-01 | -4.9382E-01 | 3.4771E-01 | -1.3134E-01 | 2.7491E-02 |
| 14 | -24.231 | 1.2236E-01 | -6.633E-02 | -5.8317E-03 | -1.5979E-02 | 2.396E-02 | -1.022E-02 | 1.9753E-03 |
| 15 | -22.849 | -3.4214E-01 | 1.2594E-01 | 2.6802E-02 | -2.9476E-02 | 8.7008E-03 | -1.2826E-03 | 9.4277E-05 |
| 16 | -7.5982 | -2.288E-01 | 1.6842E-01 | -8.8772E-02 | 3.2541E-02 | -7.9734E-03 | 1.2512E-03 | -1.1941E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | -3.0155E-03 | 1.3516E-04 |
| 14 | -1.7426E-04 | 5.2516E-06 |
| 15 | -2.3106E-06 | -4.8427E-08 |
| 16 | 6.3022E-06 | -1.4177E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.82 | mm | 0.0386 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -282.26 | mm | 2.26 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.32 | mm | 0.0426 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.86 | mm | 0.0149 | printed | TABLE-US-00021 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -2.01 | mm | 0.0161 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -287.099): element 2 is almost afocal (-282.26),
  rounded data give -287; too coarse.
