# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.13 to 4.92

- lens: US7477457B2/example-14
- source: US7477457B2
- example: Example 14, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.13 to 4.92
- half_field_deg: 40.115 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.13 to 4.92, with a half field of 40.115 to 8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.13 | 40.115 | 0.72 | 10.56 | 0.23 | 2.76 | 2.86 |
| 2 | 12.01 | 4.5 | 17.62 | 4.62 | 3.3 | 0.57 | 7.67 | 3 |
| 3 | 24.29 | 4.92 | 8.8 | 13.21 | 0.78 | 0.43 | 9.68 | 2.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.959 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 15.153 | 0.19 | air |  |
| 3 | 16.567 | 3.19 | 1.76802 / 49.24 | element 2 |
| 4 | 328.834 | d4 | air |  |
| 5 | -66.705 | 0.82 | 1.883 / 40.76 | element 3, asphere |
| 6 | 6.014 | 2.67 | air | asphere |
| 7 | -97.974 | 1.95 | 2.0017 / 20.64 | element 4 |
| 8 | -12.905 | 0.12 | air |  |
| 9 | -10.476 | 0.67 | 1.816 / 46.62 | element 5, asphere |
| 10 | -36.471 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.598 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -10.2 | d13 | air | asphere |
| 14 | 5.893 | 1.42 | 1.59201 / 67.02 | element 7 |
| 15 | 20.687 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.68 | d16 | air |  |
| 17 | 18.589 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -26.724 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.02 | 1.92323E-04 | -4.86162E-06 | 5.55922E-08 | -2.22548E-10 |
| 6 | 0.02 | 9.52228E-05 | 2.45561E-05 | -1.19859E-06 | 6.02161E-09 |
| 9 | 0.02 | 3.06753E-04 | -6.37184E-07 | 2.66117E-08 | 7.46676E-07 |
| 12 | 0 | -9.26843E-04 | 3.04592E-05 | -6.90151E-06 | 7.46676E-07 |
| 13 | 0 | 6.28294E-04 | 5.21648E-05 | -1.31953E-05 | 1.46113E-06 |
| 17 | 0 | -6.81284E-06 | 1.02822E-05 | -3.09403E-07 | 4.47496E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
