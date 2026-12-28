# Camera lens, 18 elements, 85.93 mm, f/1.44

- lens: US11061207B2/example-5
- source: US11061207B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85.93
- f_number: 1.44
- half_field_deg: 17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
18 elements and 2 aspheric surfaces. The focal length is 85.93 mm at f/1.44, with a half field of 17
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.702 | 7.08 | 2.00069 / 25.46 | element 1 |
| 2 | 208.1927 | 1.61 | air |  |
| 3 | 323.7795 | 5.56 | 1.497 / 81.54 | element 2 |
| 4 | -255.352 | 0.15 | air |  |
| 5 | -586.837 | 2 | 1.53172 / 48.84 | element 3 |
| 6 | 46.0647 | 6.29 | air |  |
| 7 | 133.7775 | 6.15 | 1.90043 / 37.37 | element 4 |
| 8 | -175.7443 | 0.9 | air |  |
| 9 | -119.2966 | 1.79 | 1.74077 / 27.79 | element 5 |
| 10 | 48.0665 | 5.63 | 1.883 / 40.76 | element 6 |
| 11 | 97.2389 | 5 | air |  |
| 12 | infinity | 21.3 | air | stop |
| 13 | 118.3626 | 3.69 | 2.00069 / 25.46 | element 7 |
| 14 | 919.1593 | 0.15 | air |  |
| 15 | 155.4376 | 12.12 | 1.497 / 81.54 | element 8 |
| 16 | -43.2257 | 1.57 | 1.69895 / 30.13 | element 9 |
| 17 | 94.6669 | 13.02 | air |  |
| 18 | -34.9995 | 1.69 | 1.51742 / 52.43 | element 10 |
| 19 | -113.9765 | 7.5 | 1.90043 / 37.37 | element 11 |
| 20 | -47.1389 | 0.5 | air |  |
| 21 | 118.903 | 10.17 | 1.497 / 81.54 | element 12 |
| 22 | -79.7618 | 1.75 | air |  |
| 23 | 110.4691 | 11.5 | 1.497 / 81.54 | element 13 |
| 24 | -71.3599 | 1.75 | 1.76182 / 26.52 | element 14 |
| 25 | -610.8861 | 0.1 | air |  |
| 26 | 128.3419 | 6.49 | 2.00272 / 19.32 | element 15 |
| 27 | -185.1127 | 0.15 | air |  |
| 28 | -632.8778 | 1.66 | 1.6727 / 32.1 | element 16 |
| 29 | 36.9776 | 3.82 | 1.788 / 47.37 | element 17 |
| 30 | 42.9226 | 5 | air |  |
| 31 | 62.2822 | 3.5 | 1.80139 / 45.45 | element 18, asphere |
| 32 | 58.028 | 33.36 | air | asphere |
| 33 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 34 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 31 | 0 | -4.8848629E-06 | -5.9531555E-08 | -1.6911446E-09 | -2.7509559E-11 | -6.9194162E-14 | 1.567654E-14 | 8.3339774E-16 |
| 32 | 0 | -3.504056E-06 | -9.4650882E-08 | -6.3778403E-10 | 4.9226155E-12 | 4.333397E-13 | 1.8470639E-14 | 7.1468814E-16 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 31 | 3.1764446E-17 | 1.0632094E-18 | 3.2780718E-20 | 9.2335503E-22 | 2.1895632E-23 | 2.9578202E-25 | -1.0820804E-26 |
| 32 | 2.6700833E-17 | 9.676248E-19 | 3.3475808E-20 | 1.0843706E-21 | 3.1342021E-23 | 6.9434672E-25 | 1.7690852E-27 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 31 | -1.3221125E-27 | -8.815166E-29 | -4.9461406E-30 |
| 32 | -1.1520714E-27 | -1.0410652E-28 | -6.9084035E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.93 | mm | 0.344 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
