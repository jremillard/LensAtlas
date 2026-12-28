# Camera lens, 13 elements, 49.86 mm, f/2.87

- lens: US9618728B2/example-2
- source: US9618728B2
- example: Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.86
- f_number: 2.87
- half_field_deg: 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Macro lens system and imaging apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 49.86 mm at f/2.87, with a half field
of 16.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 319.8036 | 1.26 | 1.80809 / 22.76 | element 1 |
| 2 | 23.3772 | 5.9 | 1.497 / 81.54 | element 2 |
| 3 | -51.1372 | 0.1 | air |  |
| 4 | 24.4472 | 4 | 1.80139 / 45.45 | element 3, asphere |
| 5 | -174.0567 | 1.6 | air |  |
| 6 | -77.7001 | 1.1 | 1.83441 / 37.28 | element 4 |
| 7 | 20 | 2.44 | air | asphere |
| 8 | -49.7917 | 0.94 | 1.5168 / 64.2 | element 5 |
| 9 | 26.1729 | 2.3 | 2.00272 / 19.32 | element 6 |
| 10 | 68.7991 | 9 | air |  |
| 11 | 99.5677 | 3.15 | 2.00069 / 25.46 | element 7 |
| 12 | -55.5067 | 2.87 | air |  |
| 13 | infinity | 16.09 | air | stop |
| 14 | -105.5167 | 2.1 | 2.001 / 29.13 | element 8 |
| 15 | -49.7055 | 0.1 | air |  |
| 16 | 93.5226 | 3.51 | 1.72916 / 54.68 | element 9 |
| 17 | -21.3233 | 0.95 | 1.84666 / 23.78 | element 10 |
| 18 | 31.9888 | 1.5 | air |  |
| 19 | 39.7142 | 3.07 | 2.001 / 29.13 | element 11 |
| 20 | -77.2366 | 1.7 | air |  |
| 21 | -84.7104 | 1 | 1.92286 / 20.88 | element 12 |
| 22 | 40.9693 | 1.87 | air |  |
| 23 | 50.6481 | 2.02 | 1.84666 / 23.78 | element 13 |
| 24 | 200.0001 | 1 | air |  |
| 25 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 26 | infinity | 24.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.37286725 | -1.3100965E-05 | 2.9799344E-06 | -6.4803649E-07 | 3.0015874E-08 | 1.6641095E-09 | -9.7963045E-11 | -6.3898804E-12 |
| 7 | -0.18577577 | -2.8440507E-05 | 6.6484074E-06 | -1.7128775E-06 | -3.618903E-09 | 1.046102E-08 | 5.5471006E-10 | -3.8544674E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 4 | -2.2118781E-13 | -1.4908567E-14 | 1.4562963E-14 | -1.3443413E-15 | -9.692044E-17 | 2.6235676E-17 | -1.2303149E-18 |
| 7 | -9.001881E-12 | -7.4316217E-13 | 1.1154343E-13 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.86 | mm | 0.199 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
