# Zoom lens, 12 elements, 6.051 to 29.961 mm, f/3.52 to 5.9

- lens: US8446678B2/example-1
- source: US8446678B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.051 to 29.961
- f_number: 3.52 to 5.9
- half_field_deg: 36.7 to 18.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 12 elements and 7 aspheric surfaces. The focal
length is 6.051 to 29.961 mm at f/3.52 to 5.9, with a half field of 36.7 to 18.35 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05144 | 3.5153 | 36.7 | 0.69759 | 8.76403 | 6.71328 | 3.72701 | 4.89961 |
| 2 | 13.53892 | 3.9369 | 18.35 | 5.66725 | 3.78602 | 5.41478 | 4.24678 | 5.65635 |
| 3 | 29.96069 | 5.9 | 18.35 | 8.06683 | 1.39487 | 1.19762 | 12.64233 | 1.50013 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.4059 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 13.2975 | 1.7 | air |  |
| 3 | infinity | 9.8 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 36.4381 | 2.2 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -25.7663 | 0.15 | air |  |
| 7 | 17.8315 | 1.8 | 1.8061 / 40.92 | element 3 |
| 8 | -233.9279 | d8 | air |  |
| 9 | -32.1125 | 0.5 | 1.816 / 46.62 | element 4 |
| 10 | 11.7079 | 0.9 | air |  |
| 11 | -15.192 | 0.6 | 1.6935 / 53.21 | element 5, asphere |
| 12 | 10.7991 | 0.5 | 1.73 / 16.5 | element 6, asphere |
| 13 | 181.3108 | d13 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 6.4405 | 2.5 | 1.83481 / 42.71 | element 7, asphere |
| 16 | -24.868 | 0.15 | air | asphere |
| 17 | 9.8973 | 1.6 | 1.6968 / 55.53 | element 8 |
| 18 | -26.3168 | 0.5 | 2.00069 / 25.46 | element 9 |
| 19 | 4.5616 | d19 | air |  |
| 20 | 10.3753 | 1.6 | 1.5254 / 56.25 | element 10, asphere |
| 21 | 46.5909 | d21 | air |  |
| 22 | -168.9561 | 0.6 | 2.14352 / 17.77 | element 11 |
| 23 | 13.4785 | 2 | 1.51633 / 64.14 | element 12 |
| 24 | -16.0741 | 0.6 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.3249 | 1.0839E-05 | 7.8637E-08 | -6.4086E-10 |
| 11 | -0.2922 | 3.1163E-04 | -9.517E-05 | 4.6713E-06 |
| 12 | -1.0223 | -3.5011E-04 | 2.0097E-05 | 0 |
| 13 | -4.8409 | 2.1889E-04 | -8.0961E-05 | 4.5756E-06 |
| 15 | -0.593 | 1.5571E-04 | -1.0264E-05 | 2.3514E-06 |
| 16 | -0.7654 | 6.6618E-04 | -1.8971E-05 | 3.653E-06 |
| 20 | -0.5416 | -5.547E-05 | 6.2894E-06 | -2.3499E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05144 | mm | 0.0242 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50052 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 36.7 deg, position 1 | 3.84 | mm | 0.0768 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 13.53892 | mm | 0.0542 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5252 | mm | 0.00677 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 29.96069 | mm | 0.12 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50164 | mm | 0.015 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
