# Miniature camera lens, 5 elements, 2.89 mm, f/2.35

- lens: US8817385B2/embodiment-10
- source: US8817385B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 2.35
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.89 mm at f/2.35, with a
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
| 1 | infinity | -0.044 | air | stop |
| 2 | 1.488 | 0.667 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.097 | 0.171 | air | asphere |
| 4 | -2.691 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | -45.454 | 0.183 | air | asphere |
| 6 | -3.27 | 0.417 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.716 | 0.15 | air | asphere |
| 8 | -0.577 | 0.26 | 1.65 / 21.4 | element 4, asphere |
| 9 | -0.719 | 0.323 | air | asphere |
| 10 | -6.07 | 0.329 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.244 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.13314 | -3.145E-02 | 4.4657E-02 | -6.1509E-01 | 1.318E+00 | -1.1483E+00 | -1.6342E+00 | 0 |
| 3 | -1 | -2.7115E-01 | -7.0868E-02 | -5.221E-01 | -1.4708E-01 | 1.3608E+00 | -1.2107E+00 | 0 |
| 4 | -1 | -5.2289E-01 | 3.8551E-01 | -1.3528E+00 | 1.508E+00 | 4.0921E-01 | -4.5937E-01 | 0 |
| 5 | -1 | -3.0427E-01 | 3.8703E-01 | -6.5783E-01 | 1.2567E-01 | 1.0951E+00 | -9.0948E-01 | 0 |
| 6 | -1 | -2.0767E-01 | 1.9976E-01 | 1.8066E-01 | -2.8129E-01 | -1.1903E+00 | 3.433E+00 | -2.362E+00 |
| 7 | -0.50197 | 6.9219E-01 | -2.0408E-01 | 1.229E-01 | 3.503E-01 | -3.1276E-01 | 2.2792E-01 | 2.9514E-02 |
| 8 | -2.1865 | 7.6563E-01 | -8.8251E-01 | 7.3659E-01 | -6.4094E-01 | 2.5913E-01 | 1.9423E-01 | -2.4404E-01 |
| 9 | -2.3794 | 3.7611E-01 | -3.1599E-01 | 1.7677E-01 | 4.6446E-02 | -8.2029E-02 | -4.3235E-02 | 3.6084E-02 |
| 10 | -0.89434 | -1.6609E-01 | 1.0374E-01 | -8.4208E-02 | 4.7148E-02 | 2.3663E-02 | -3.1075E-02 | 7.4468E-03 |
| 11 | -9.8599 | -1.2727E-01 | 7.7821E-02 | -4.5949E-02 | 1.4083E-02 | -1.0027E-03 | -5.0648E-04 | 8.3624E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.37 | mm | 0.019 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.48 | mm | 0.0358 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.33 | mm | 0.131 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.9 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -16.1273): meniscus element, 3-decimal radii are too
  coarse (table -16.13, printed -16.33).
