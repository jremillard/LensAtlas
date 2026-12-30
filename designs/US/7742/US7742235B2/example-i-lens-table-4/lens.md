# Zoom lens, 6 elements, 4.75 to 16.623 mm, f/2.89 to 6.01

- lens: US7742235B2/example-i-lens-table-4
- source: US7742235B2
- example: Example I lens table 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 16.623
- f_number: 2.89 to 6.01
- half_field_deg: 38.21 to 19.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 4.75 to 16.623 mm at f/2.89 to 6.01,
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
| 1 | 4.75 | 2.89092 | 38.207 | 13.0581 | 2.7747 | 4.0755 | 0.895776 |
| 2 | 8.7827 | 3.98676 | 19.1035 | 5.7304 | 8.9965 | 2.8996 | 0.868872 |
| 3 | 16.6234 | 6.01488 | 19.1035 | 1.356 | 18.0063 | 1.1907 | 0.906162 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.16232 | 1 | 2.0006 / 30 | element 1 |
| 2 | 5.19498 | 1.2617 | air | asphere |
| 3 | 9.00525 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 22.62464 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.42304 | 2.5 | 1.80359 / 40.8 | element 3, asphere |
| 7 | -13.01458 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.87009 | 0.4769 | air |  |
| 9 | 15.94168 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 10 | -15.94168 | d10 | air |  |
| 11 | 34.991 | 1.52 | 1.66547 / 55.2 | element 6, asphere |
| 12 | -16.75451 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.1479 | 5.84081E-04 | -1.59129E-05 | 9.35039E-07 | -1.00059E-09 | -8.10532E-10 | 1.45996E-11 |
| 3 | 0 | 1.02754E-04 | -7.33764E-06 | 2.78746E-07 | 1.42049E-08 | -9.12058E-10 | 1.51972E-11 |
| 6 | -0.222393 | -3.44968E-04 | 4.67676E-06 | -2.18334E-06 | 1.50099E-07 | 0 | 0 |
| 11 | 0 | 1.42464E-04 | -3.98955E-05 | -5.82163E-07 | 0 | 0 | 0 |
| 12 | 0 | 5.02376E-04 | -4.01397E-05 | -2.26263E-06 | 1.08415E-07 | -1.81695E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | lens table of Example I lens table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8958 | mm | 0.006 | printed | lens table of Example I lens table 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.207 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example I lens table 4 in text.md |
| f_2 | focal length | position 2 | 8.7827 | mm | 0.0351 | printed | lens table of Example I lens table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.86891 | mm | 0.006 | printed | lens table of Example I lens table 4 in text.md |
| f_3 | focal length | position 3 | 16.6234 | mm | 0.0665 | printed | lens table of Example I lens table 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.90625 | mm | 0.00831 | printed | lens table of Example I lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
