# Zoom lens, 7 elements, 4.747 to 16.557 mm, f/2.86 to 5.65

- lens: US7593166B2/example-i-lens-table-8
- source: US7593166B2
- example: Example I-8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.747 to 16.557
- f_number: 2.86 to 5.65
- half_field_deg: 38.24 to 12.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.747 to 16.557 mm at f/2.86 to 5.65,
with a half field of 38.24 to 12.16 degrees. The table gives 3 positions.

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
| 1 | 4.747 | 2.86224 | 38.2375 | 14.5402 | 2.7747 | 4.4536 | 0.898413 |
| 2 | 8.7872 | 3.73506 | 22.4173 | 5.5848 | 7.6153 | 4.3595 | 0.855095 |
| 3 | 16.557 | 5.65088 | 12.1622 | 1.356 | 17.6378 | 2.4331 | 0.870941 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.4187 | 1 | 1.9 / 34.5 | element 1 |
| 2 | 5.19221 | 1.4773 | air | asphere |
| 3 | 8.06609 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 13.45253 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.39428 | 2.1 | 1.80359 / 40.8 | element 3, asphere |
| 7 | -24.62172 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.94896 | 0.4769 | air |  |
| 9 | 17.44025 | 0.4 | 1.84666 / 23.8 | element 5 |
| 10 | 15.55812 | 1.1441 | 1.7725 / 49.6 | element 6 |
| 11 | -15.55812 | d11 | air |  |
| 12 | 34.991 | 1.52 | 1.66547 / 55.2 | element 7, asphere |
| 13 | -19.99 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.49182 | 1.008E-03 | -3.78E-05 | 1.555E-06 | -1.02E-08 | -8.12E-10 | 1.52E-11 |
| 3 | 0 | 1.087E-04 | -2.41E-05 | 1.066E-06 | -1.34E-08 | -3.75E-10 | 8.838E-12 |
| 6 | -0.212911 | -3.65E-04 | 2.488E-05 | -8.4E-06 | 9.511E-07 | 0 | 0 |
| 12 | 0 | 5.012E-05 | 9.456E-06 | -8.34E-07 | 0 | 0 | 0 |
| 13 | 0 | 4.469E-04 | -3.48E-05 | 4.387E-06 | -3.34E-07 | 8.036E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.747 | mm | 0.019 | printed | lens table of Example I-8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89843 | mm | 0.006 | printed | lens table of Example I-8 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.2374 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example I-8 in text.md |
| f_2 | focal length | position 2 | 8.7872 | mm | 0.0351 | printed | lens table of Example I-8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.85513 | mm | 0.006 | printed | lens table of Example I-8 in text.md |
| f_3 | focal length | position 3 | 16.557 | mm | 0.0662 | printed | lens table of Example I-8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87103 | mm | 0.006 | printed | lens table of Example I-8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
