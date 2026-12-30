# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.05 to 4.82

- lens: US7477457B2/example-4
- source: US7477457B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.05 to 4.82
- half_field_deg: 40.06 to 8.805
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.05 to 4.82, with a half field of 40.06 to 8.805 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.05 | 40.06 | 0.72 | 10.83 | 2.75 | 2.86 |
| 2 | 12.01 | 4.41 | 17.59 | 5.37 | 3.84 | 8.06 | 3.05 |
| 3 | 24.29 | 4.82 | 8.805 | 13.24 | 0.65 | 10.08 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.367 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 15.608 | 0.29 | air |  |
| 3 | 17.741 | 3.14 | 1.76802 / 49.24 | element 2 |
| 4 | 3497.716 | d4 | air |  |
| 5 | -45.639 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 5.95 | 2.73 | air | asphere |
| 7 | -255.106 | 1.84 | 1.92286 / 18.9 | element 4 |
| 8 | -15.843 | 0.68 | 1.83481 / 42.71 | element 5 |
| 9 | -58.807 | d9 | air | asphere |
| 10 | infinity | 0.1 | air | stop |
| 11 | 5.586 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 12 | -11.262 | 0.1 | air | asphere |
| 13 | 5.436 | 1.38 | 1.59201 / 67.02 | element 7 |
| 14 | 13.074 | 0.8 | 2.00069 / 25.46 | element 8 |
| 15 | 3.469 | d15 | air |  |
| 16 | 19.614 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 17 | -26.892 | d17 | air |  |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.17672E-04 | -5.32946E-06 | 7.95875E-08 | -5.34232E-10 |
| 6 | 0 | 1.20203E-04 | 2.54566E-05 | -1.22695E-06 | 2.02973E-08 |
| 9 | 19.659 | -2.47017E-04 | -1.58699E-06 | -1.04315E-07 | 0 |
| 11 | 0 | -8.71078E-04 | -4.22508E-07 | -1.92565E-06 | 3.14754E-07 |
| 12 | 0 | 5.15823E-04 | 1.00484E-05 | -2.824E-06 | 4.47946E-07 |
| 16 | 0 | 6.80361E-06 | 1.09868E-05 | -3.72817E-07 | 5.90895E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
