# Miniature camera lens, 5 elements, 3.29 mm, f/2.3

- lens: US8817385B2/embodiment-7
- source: US8817385B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.29
- f_number: 2.3
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.29 mm at f/2.3, with a
half field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.223 | air | stop |
| 2 | 1.222 | 0.561 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.203 | 0.194 | air | asphere |
| 4 | 4.583 | 0.27 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.593 | 0.171 | air | asphere |
| 6 | -9.206 | 0.42 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.801 | 0.13 | air | asphere |
| 8 | -0.766 | 0.361 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.953 | 0.499 | air | asphere |
| 10 | -1.218 | 0.434 | 1.544 / 55.9 | element 5, asphere |
| 11 | 29.25 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.247 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.20823 | -1.5601E-02 | 1.6225E-01 | -5.3252E-01 | 9.0782E-01 | -5.1456E-01 | -2.5526E-01 | 0 |
| 3 | 2.2377 | -1.2814E-01 | 2.4647E-02 | -4.765E-02 | -6.9337E-01 | 5.0095E-01 | -5.8443E-01 | 0 |
| 4 | -20 | -6.1915E-01 | 3.275E-01 | -1.2497E+00 | 1.246E+00 | 4.5299E-01 | -1.2299E+00 | 0 |
| 5 | -0.42417 | -4.0119E-01 | 3.7949E-01 | -4.2583E-01 | -1.8399E-01 | 1.0461E+00 | -3.8631E-01 | 0 |
| 6 | -1 | 1.1033E-02 | 4.16E-01 | -2.8706E-02 | -4.2066E-01 | -1.2194E+00 | 3.4416E+00 | -2.1947E+00 |
| 7 | -0.63745 | 6.9696E-01 | -1.6015E-01 | 1.5275E-01 | 2.9951E-01 | -3.7929E-01 | 1.395E-01 | -1.1259E-01 |
| 8 | -2.1912 | 7.7386E-01 | -8.2303E-01 | 8.4558E-01 | -6.5923E-01 | 1.4371E-01 | 1.8843E-01 | -1.2459E-01 |
| 9 | -1.1168 | 3.7818E-01 | -2.1561E-01 | 1.7102E-01 | 4.4316E-02 | -8.1419E-02 | -4.3827E-02 | 3.3316E-02 |
| 10 | -4.8785 | -1.1043E-01 | 1.0374E-01 | -1.1571E-01 | 5.5927E-02 | 2.9237E-02 | -2.9896E-02 | 6.3162E-03 |
| 11 | -1 | -5.0683E-02 | 2.5786E-02 | -2.9297E-02 | 1.33E-02 | -1.6619E-03 | -5.8056E-04 | 1.5925E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.29 | mm | 0.0132 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.96 | mm | 0.0317 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.59 | mm | 0.0127 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -24.7 | mm | 0.198 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.14 | mm | 0.0171 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
