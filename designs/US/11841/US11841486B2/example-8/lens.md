# Camera lens, 12 elements, 51.521 mm, f/1.03

- lens: US11841486B2/example-8
- source: US11841486B2
- example: Example 8, TABLE-US-00029 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.521
- f_number: 1.03
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements and 2 aspheric surfaces. The focal length is 51.521 mm at f/1.03, with a half field of
15.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1250 | 2.4 | 1.50911 / 53.29 | element 1 |
| 2 | 58.56667 | 12.004 | air |  |
| 3 | 63.53662 | 10.3 | 1.55032 / 75.5 | element 2 |
| 4 | -324.18577 | 1.01 | air |  |
| 5 | 91.24308 | 4.145 | 1.55032 / 75.5 | element 3 |
| 6 | 237.79601 | 0.2 | air |  |
| 7 | 41.36102 | 10.25 | 1.59282 / 68.62 | element 4 |
| 8 | 108.29456 | 0.2 | air |  |
| 9 | 35.06677 | 7.9 | 2.00069 / 25.46 | element 5 |
| 10 | 76.31696 | 0.806 | air |  |
| 11 | 90.22442 | 1.5 | 1.7888 / 28.43 | element 6 |
| 12 | 28.87926 | 2.968 | air |  |
| 13 | 53.65263 | 1.5 | 1.89286 / 20.36 | element 7 |
| 14 | 23.13445 | 7 | air |  |
| 15 | infinity | 11 | air | stop |
| 16 | -16.70584 | 1.943 | 1.68948 / 31.02 | element 8, asphere |
| 17 | -24.50468 | 0.2 | air | asphere |
| 18 | 44.48608 | 6.995 | 1.883 / 39.22 | element 9 |
| 19 | -26.79392 | 1.11 | 1.71036 / 29.48 | element 10 |
| 20 | 33.02652 | 1.005 | air |  |
| 21 | 48.60027 | 9.237 | 1.8515 / 40.78 | element 11 |
| 22 | -19.88726 | 1.21 | 1.56738 / 42.37 | element 12 |
| 23 | -131.23867 | 15.401 | air |  |
| 24 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 16 | 0 | 7.057038E-05 | 1.9198543E-05 | -3.3289534E-06 | -9.0333134E-08 | 9.0099971E-08 | -4.1396511E-09 | -1.4390577E-09 |
| 17 | 0 | 6.6014243E-05 | 1.9606733E-05 | -4.2582967E-06 | 1.4153915E-07 | 9.0936965E-08 | -1.1106603E-08 | -8.1411034E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 16 | 1.2641084E-10 | 1.3445189E-11 | -1.7282916E-12 | -6.2059351E-14 | 1.2881202E-14 | 2.3758855E-17 | -5.0325955E-17 |
| 17 | 1.9638299E-10 | 1.0722851E-12 | -1.7929595E-12 | 3.9257132E-14 | 9.2275563E-15 | -3.3269509E-16 | -2.5409216E-17 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 16 | 9.0421501E-19 | 8.0548323E-20 | -2.471798E-21 |
| 17 | 1.1130994E-18 | 2.9170042E-20 | -1.3898997E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.521 | mm | 0.206 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
