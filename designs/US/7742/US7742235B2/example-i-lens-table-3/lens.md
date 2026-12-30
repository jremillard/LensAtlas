# Zoom lens, 6 elements, 4.75 to 16.623 mm, f/2.92 to 6.24

- lens: US7742235B2/example-i-lens-table-3
- source: US7742235B2
- example: Example I lens table 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 16.623
- f_number: 2.92 to 6.24
- half_field_deg: 38.21 to 19.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 4.75 to 16.623 mm at f/2.92 to 6.24,
with a half field of 38.21 to 19.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.75 | 2.91931 | 38.2096 | 12.7231 | 2.7747 | 3.8166 | 0.892573 |
| 2 | 8.7832 | 4.10304 | 19.1048 | 5.7209 | 9.2104 | 2.4377 | 0.861889 |
| 3 | 16.6232 | 6.24411 | 19.1048 | 1.356 | 17.7817 | 0.523 | 0.920227 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 348.71565 | 1 | 1.9 / 34.5 | element 1 |
| 2 | 5.11743 | 1.0982 | air | asphere |
| 3 | 8.60483 | 1.6 | 2.0017 / 20.6 | element 2, asphere |
| 4 | 30.84142 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.27847 | 2.5 | 1.80359 / 40.8 | element 3, asphere |
| 7 | -15.61139 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.70767 | 0.4769 | air |  |
| 9 | 16.23107 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 10 | -16.23107 | d10 | air |  |
| 11 | 34.991 | 1.52 | 1.66547 / 55.2 | element 6, asphere |
| 12 | -14.0405 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.04746 | 4.34782E-04 | -4.45985E-06 | 2.68778E-07 | 7.65052E-09 | -8.10532E-10 | 1.45996E-11 |
| 3 | 0 | 1.02754E-04 | 3.0772E-06 | -3.30368E-07 | 2.55601E-08 | -8.95898E-10 | 1.24061E-11 |
| 6 | -0.23668 | -3.53979E-04 | 4.71708E-06 | -4.41748E-06 | 5.97823E-07 | 0 | 0 |
| 11 | 0 | 5.30285E-04 | -4.59845E-05 | 6.18884E-07 | 0 | 0 | 0 |
| 12 | 0 | 1.04619E-03 | -5.49066E-05 | -1.37954E-07 | 3.11468E-08 | -1.2956E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | lens table of Example I lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89259 | mm | 0.006 | printed | lens table of Example I lens table 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.2096 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example I lens table 3 in text.md |
| f_2 | focal length | position 2 | 8.7832 | mm | 0.0351 | printed | lens table of Example I lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.86193 | mm | 0.006 | printed | lens table of Example I lens table 3 in text.md |
| f_3 | focal length | position 3 | 16.6232 | mm | 0.0665 | printed | lens table of Example I lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.92033 | mm | 0.00831 | printed | lens table of Example I lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
