# Miniature camera lens, 4 elements, 3.14 mm, f/2.06

- lens: US9995908B2/embodiment-2
- source: US9995908B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.14
- f_number: 2.06
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.14 mm at f/2.06, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.161 | air | stop |
| 2 | 1.627 | 0.697 | 1.518 / 63.5 | element 1, asphere |
| 3 | -125 | 0.419 | air | asphere |
| 4 | -1.903 | 0.295 | 1.671 / 19.5 | element 2, asphere |
| 5 | -7.482 | 0.21 | air | asphere |
| 6 | 2.484 | 0.561 | 1.544 / 55.9 | element 3, asphere |
| 7 | -7.815 | 0.319 | air | asphere |
| 8 | 1.322 | 0.462 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.884 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.389 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3469 | -2.6351E-02 | 3.3428E-01 | -1.5029E+00 | 3.0151E+00 | -3.0551E+00 | 1.1559E+00 | 0 |
| 3 | -90 | -1.3699E-01 | 1.9127E-01 | -1.128E+00 | 2.1652E+00 | -1.8457E+00 | 5.6725E-01 | 0 |
| 4 | -21.805 | -7.9687E-01 | 1.609E+00 | -3.1379E+00 | 5.3026E+00 | -4.487E+00 | 1.4006E+00 | 0 |
| 5 | 17.397 | -4.6143E-01 | 3.7186E-01 | 6.0608E-01 | -1.5225E+00 | 1.6316E+00 | -6.3627E-01 | 0 |
| 6 | -7.0104 | -8.133E-02 | -2.5928E-01 | 5.8881E-01 | -5.9166E-01 | 3.1501E-01 | -8.8769E-02 | 1.0569E-02 |
| 7 | 4.8183 | 9.8328E-02 | -3.7387E-01 | 4.5949E-01 | -2.9239E-01 | 1.051E-01 | -2.0412E-02 | 1.6389E-03 |
| 8 | -1.6858 | -3.6835E-01 | 2.08E-02 | 1.0777E-01 | -5.6345E-02 | 1.2922E-02 | -1.454E-03 | 6.5045E-05 |
| 9 | -3.0085 | -1.9833E-01 | 8.6955E-02 | -2.3498E-02 | 2.8117E-03 | 1.3861E-04 | -6.3192E-05 | 3.9113E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.14 | mm | 0.0126 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.11 | mm | 0.0249 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.89 | mm | 0.0311 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.53 | mm | 0.0282 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.81 | mm | 0.0625 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
