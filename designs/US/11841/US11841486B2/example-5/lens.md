# Camera lens, 12 elements, 50.617 mm, f/1.03

- lens: US11841486B2/example-5
- source: US11841486B2
- example: Example 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.617
- f_number: 1.03
- half_field_deg: 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements and 2 aspheric surfaces. The focal length is 50.617 mm at f/1.03, with a half field of
15.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -165.93122 | 2.4 | 1.56037 / 43.68 | element 1 |
| 2 | 76.27518 | 8.339 | air |  |
| 3 | 203.54358 | 10 | 1.59522 / 67.73 | element 2 |
| 4 | -111.8701 | 1.01 | air |  |
| 5 | 56.7417 | 5.365 | 1.89286 / 20.36 | element 3 |
| 6 | 102.45084 | 0.2 | air |  |
| 7 | 44.31471 | 10.25 | 1.59522 / 67.73 | element 4 |
| 8 | 292.61942 | 0.2 | air |  |
| 9 | 32.8551 | 8.595 | 1.69253 / 56.87 | element 5 |
| 10 | 115.66155 | 1.5 | 1.78472 / 25.68 | element 6 |
| 11 | 31.63618 | 2.819 | air |  |
| 12 | 63.5266 | 1.5 | 1.89286 / 20.36 | element 7 |
| 13 | 23.88347 | 7 | air |  |
| 14 | infinity | 11 | air | stop |
| 15 | -16.3457 | 2.837 | 1.68948 / 31.02 | element 8, asphere |
| 16 | -22.88973 | 0.2 | air | asphere |
| 17 | 45.14005 | 6.141 | 1.90043 / 37.37 | element 9 |
| 18 | -33.79047 | 1.11 | 1.70834 / 29.58 | element 10 |
| 19 | 33.2067 | 1.12 | air |  |
| 20 | 51.98052 | 8.5 | 1.90043 / 37.37 | element 11 |
| 21 | -22.44701 | 1.21 | 1.60763 / 37.24 | element 12 |
| 22 | -201.05993 | 15.436 | air |  |
| 23 | infinity | 2.85 | 1.54763 / 54.98 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 15 | 0 | 3.1181867E-05 | 1.4794096E-05 | -2.8122797E-06 | 8.9003214E-08 | 6.9213577E-08 | -8.7233682E-09 | -8.179911E-10 |
| 16 | 0 | 2.6530803E-05 | 1.5226995E-05 | -3.5186055E-06 | 2.0389209E-07 | 7.3115649E-08 | -1.1688257E-08 | -5.0238456E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 15 | 1.9725575E-10 | 3.0890969E-12 | -2.3953381E-12 | 4.0298515E-14 | 1.6625829E-14 | -5.7273231E-16 | -6.1842548E-17 |
| 16 | 1.9915512E-10 | -2.4972651E-12 | -1.7930323E-12 | 6.6348784E-14 | 9.1585232E-15 | -4.648154E-16 | -2.5090883E-17 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 15 | 2.7969524E-18 | 9.5479576E-20 | -4.9925629E-21 |
| 16 | 1.486908E-18 | 2.8685321E-20 | -1.8543937E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.617 | mm | 0.202 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
