# Zoom lens, 9 elements, 5.06 to 24.28 mm, f/3.23 to 5.07

- lens: US7477457B2/example-13
- source: US7477457B2
- example: Example 13, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.28
- f_number: 3.23 to 5.07
- half_field_deg: 40.095 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.28 mm at f/3.23 to 5.07, with a half field of 40.095 to 8.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.23 | 40.095 | 0.71 | 10.96 | 0.2 | 2.75 | 2.8 |
| 2 | 12 | 4.54 | 17.535 | 5.09 | 3.46 | 0.57 | 7.12 | 2.94 |
| 3 | 24.28 | 5.07 | 8.8 | 13.51 | 0.85 | 0.4 | 9.46 | 2.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.847 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 16.542 | 0.29 | air |  |
| 3 | 18.208 | 3.02 | 1.883 / 40.76 | element 2 |
| 4 | 3582.698 | d4 | air |  |
| 5 | -43.179 | 0.79 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 5.891 | 2.64 | air | asphere |
| 7 | -157590.062 | 1.91 | 1.94595 / 17.98 | element 4 |
| 8 | -15.395 | 0.67 | 1.8061 / 40.92 | element 5 |
| 9 | -175.34 | d9 | air | asphere |
| 10 | infinity | 0.1 | air | stop |
| 11 | 5.417 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 12 | -10.144 | d12 | air | asphere |
| 13 | 5.942 | 1.42 | 1.59201 / 67.02 | element 7 |
| 14 | 24.078 | 0.8 | 2.00069 / 25.46 | element 8 |
| 15 | 3.618 | d15 | air |  |
| 16 | 17.723 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 17 | -30.024 | d17 | air |  |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.4165E-04 | -7.80486E-06 | 1.53963E-07 | -1.21087E-09 |
| 6 | 0 | 1.85981E-04 | 2.55754E-05 | -1.92596E-06 | 3.81224E-08 |
| 9 | -4.077 | -3.33609E-04 | 6.19746E-06 | -2.40693E-07 | 4.21649E-10 |
| 11 | 0 | -1.0064E-03 | 2.89626E-05 | -5.10096E-06 | 7.01287E-07 |
| 12 | 0 | 6.9246E-04 | 4.80286E-05 | -9.42465E-06 | 1.22823E-06 |
| 16 | 0 | 3.67077E-05 | 1.0776E-05 | -3.84914E-07 | 6.38037E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 24.28 | mm | 0.0971 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
