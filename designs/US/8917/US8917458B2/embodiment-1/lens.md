# Miniature camera lens, 5 elements, 3.44 mm, f/2.4

- lens: US8917458B2/embodiment-1
- source: US8917458B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.44
- f_number: 2.4
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.44 mm at f/2.4, with a
half field of 33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.017 | air | stop |
| 2 | 1.87071 | 0.679 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.4252 | 0.164 | air | asphere |
| 4 | -42.5409 | 0.262 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.72058 | 0.271 | air | asphere |
| 6 | 3.9885 | 0.291 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.71123 | 0.111 | air | asphere |
| 8 | 3.8645 | 1.311 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.90317 | 0.205 | air | asphere |
| 10 | -3.3276 | 0.301 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.93097 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.099 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -10.0429 | 1.72321E-01 | -2.24392E-01 | 2.12128E-01 | -1.81962E-01 | 3.40733E-02 | -2.44759E-02 |
| 3 | -20 | -5.12951E-02 | -8.67835E-02 | -9.7063E-03 | 7.05506E-02 | -8.40712E-02 | 1.78455E-03 |
| 4 | 3 | -7.62866E-02 | -1.30829E-01 | 3.32345E-01 | -6.83477E-01 | 8.26478E-01 | -3.8975E-01 |
| 5 | -5.58279 | -5.31995E-02 | -5.60765E-02 | 1.7536E-01 | -4.12145E-01 | 3.859E-01 | -1.45054E-01 |
| 6 | 2.87778 | -1.71858E-01 | -1.06035E-01 | 3.10811E-01 | -3.88738E-01 | 1.70125E-01 | -7.99886E-03 |
| 7 | -8.48978 | -1.51823E-01 | -6.62594E-02 | 1.29561E-01 | -6.54373E-02 | 4.65082E-02 | -9.91422E-03 |
| 8 | -2.63497 | -7.03184E-02 | 4.72475E-02 | -2.10209E-01 | 3.04954E-01 | -1.72037E-01 | 3.43317E-02 |
| 9 | -4.96705 | -7.44926E-02 | 1.27054E-01 | -1.28219E-01 | 6.61213E-02 | -1.69403E-02 | 1.42253E-03 |
| 10 | 0.84211 | -3.45787E-02 | -4.89525E-02 | 3.42083E-02 | -7.8788E-03 | -1.75314E-03 | 8.46837E-04 |
| 11 | -7.009 | -8.74684E-02 | 3.30658E-02 | -1.08876E-02 | 1.99356E-03 | -2.30355E-04 | 2.06918E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.74 | mm | 0.0219 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.65 | mm | 0.117 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.49 | mm | 0.0119 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.33 | mm | 0.0106 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
