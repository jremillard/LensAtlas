# Miniature camera lens, 4 elements, 4.76 mm, f/2.47

- lens: US8315000B2/table-3
- source: US8315000B2
- example: TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4.76 mm at f/2.47.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.47 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.57.
- Image: surface 12, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 9.679 | 1.21 | 1.68980 / 52.8 | element 1, asphere |
| 3 | -2.675 | 0.1 | air | asphere |
| 4 | 8.547 | 0.55 | 1.83310 / 24.0 | element 2, asphere |
| 5 | 2.572 | 1 | air | asphere |
| 6 | -2.862 | 1.18 | 1.53175 / 56.0 | element 3, asphere |
| 7 | -1.365 | 0.1 | air | asphere |
| 8 | 2.866 | 0.83 | 1.53175 / 56.0 | element 4, asphere |
| 9 | 1.209 | 1 | air | asphere |
| 10 | infinity | 1 | 1.51630 / 64.1 | filter or cover glass |
| 11 | infinity | 0.211836 | air |  |
| 12 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -16.0232 | -2.58667E-02 | -6.27441E-03 | -3.79239E-03 | -1.5102E-05 | 0 |
| 3 | 1.31541 | -3.83529E-03 | 3.8589E-03 | -1.36533E-03 | -9.588E-06 | 0 |
| 4 | 8.28411 | -2.78721E-02 | 1.22904E-02 | -1.30477E-03 | -1.5753E-04 | 0 |
| 5 | -2.78259 | -1.00014E-02 | 5.88976E-03 | -7.58E-07 | -2.33271E-04 | 0 |
| 6 | -1.03137 | 3.1241E-02 | -1.39736E-02 | 3.37748E-03 | -1.67508E-04 | 0 |
| 7 | -3.00934 | -2.34895E-02 | 1.91668E-03 | 1.23258E-04 | -1.13478E-04 | 3.6866E-05 |
| 8 | -6.11849 | -3.19619E-02 | 5.89726E-03 | -9.75743E-04 | 1.131E-04 | -6.274E-06 |
| 9 | -4.34065 | -2.50101E-02 | 4.52276E-03 | -6.89189E-04 | 5.7043E-05 | -2.046E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.8 for the last distance. There the rays do not meet: they come together 0.2118
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
