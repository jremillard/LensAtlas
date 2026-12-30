# Zoom lens, 7 elements, 4.762 to 16.552 mm, f/2.88 to 5.67

- lens: US7593166B2/example-i
- source: US7593166B2
- example: Example I-1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.762 to 16.552
- f_number: 2.88 to 5.67
- half_field_deg: 38.1 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.762 to 16.552 mm at f/2.88 to 5.67,
with a half field of 38.1 to 12.05 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7618 | 2.87953 | 38.101 | 14.5363 | 2.7689 | 4.5375 | 0.90253 |
| 2 | 8.8 | 3.7894 | 22.2577 | 5.7926 | 7.9799 | 4.1518 | 0.900029 |
| 3 | 16.5521 | 5.66796 | 12.0465 | 1.356 | 17.7164 | 2.4331 | 0.96509 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.85931 | 1 | 1.9 / 34.5 | element 1 |
| 2 | 5.24553 | 1.5147 | air | asphere |
| 3 | 8.11887 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 13.20028 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.51384 | 2.1 | 1.80359 / 40.8 | element 3, asphere |
| 7 | -22.0327 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 4.05898 | 0.4769 | air |  |
| 9 | 15.44748 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 10 | -15.44748 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | -17.21651 | d11 | air |  |
| 12 | 34.991 | 1.52 | 1.66547 / 55.2 | element 7, asphere |
| 13 | -20.18062 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.5041 | 1.005E-03 | -3.77E-05 | 1.551E-06 | -1.04E-08 | -8.23E-10 | 1.458E-11 |
| 3 | 0 | 1.068E-04 | -2.41E-05 | 1.066E-06 | -1.34E-08 | -3.81E-10 | 8.462E-12 |
| 6 | -0.206055 | -3.38E-04 | 2.708E-05 | -9.01E-06 | 1.047E-06 | 0 | 0 |
| 12 | 0 | 7.133E-05 | 1.092E-05 | -8.95E-07 | 0 | 0 | 0 |
| 13 | 0 | 4.84E-04 | -2.97E-05 | 4.478E-06 | -3.54E-07 | 8.473E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7618 | mm | 0.019 | printed | lens table of Example I-1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.90255 | mm | 0.006 | printed | lens table of Example I-1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.101 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example I-1 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.0352 | printed | lens table of Example I-1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.90007 | mm | 0.006 | printed | lens table of Example I-1 in text.md |
| f_3 | focal length | position 3 | 16.5521 | mm | 0.0662 | printed | lens table of Example I-1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.96517 | mm | 0.006 | printed | lens table of Example I-1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Half field at position 3: the patent prints 2.0465, a lost digit. The image height of 3.6 mm and
  the other examples show that 12.0465 is meant.
