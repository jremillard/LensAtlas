# Zoom lens, 10 elements, 2.89 to 7.81 mm, f/2

- lens: US8654451B2/example-4
- source: US8654451B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.89 to 7.81
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 2 aspheric surfaces. The focal length is 2.89 to 7.81 mm
at f/2. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d10 | d19 |
|---|---|---|---|---|---|---|
| 1 | 2.89 | 2 | not given | 17.1 | 8.56 | 1 |
| 2 | 7.81 | not given | not given | 1.67 | 1.42 | 8.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.0007 | 1.3 | 1.71736 / 29.52 | element 1 |
| 2 | 10.5812 | 3.75 | air |  |
| 3 | infinity | 0.86 | 1.8 / 29.84 | element 2 |
| 4 | 9.9517 | 3 | air |  |
| 5 | -39.8104 | 0.84 | 1.51742 / 52.43 | element 3 |
| 6 | 13.3628 | 3.35 | 1.92286 / 20.88 | element 4 |
| 7 | -68.9983 | 1.08 | air |  |
| 8 | -15.6001 | 1.2 | 1.56883 / 56.36 | element 5 |
| 9 | -26.4997 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 14.3963 | 3.78 | 1.56868 / 58.27 | element 6, asphere |
| 12 | -18.7999 | 0.21 | air | asphere |
| 13 | 136.6379 | 0.76 | 1.56732 / 42.82 | element 7 |
| 14 | 16.9648 | 1.31 | air |  |
| 15 | 16.8005 | 4.15 | 1.497 / 81.54 | element 8 |
| 16 | -12.205 | 0.27 | air |  |
| 17 | 36.9909 | 1 | 1.90366 / 31.32 | element 9 |
| 18 | 7.1885 | 4.06 | 1.497 / 81.54 | element 10 |
| 19 | -25.4051 | d19 | air |  |
| 20 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 6.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 11 | -1 | 2.4731528E-05 | -1.4767865E-04 | 1.2847457E-05 | -2.0140639E-06 | -1.5435412E-07 | -3.2362239E-09 | 2.2106502E-09 |
| 12 | -1 | 1.8590957E-05 | 1.5466911E-04 | 2.4768486E-06 | 9.8925372E-07 | -6.5535922E-07 | 6.5461995E-08 | -1.7615358E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 11 | -1.2205481E-10 | -6.3333639E-14 | -7.0882731E-13 | -1.1822955E-14 | -8.3289647E-15 | -3.763946E-15 | -1.1749231E-15 |
| 12 | 4.9113926E-11 | 2.4295615E-13 | -5.6507494E-14 | -9.7015623E-15 | -2.2335941E-16 | -2.5893401E-17 | -5.7284309E-16 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 11 | -5.860995E-17 | 2.1872059E-17 | 1.8959254E-18 | 3.020769E-19 |
| 12 | -3.0890818E-16 | 5.1693973E-17 | 2.2419712E-18 | 1.0512788E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.89 | mm | 0.0116 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 7.81 | mm | 0.0312 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
