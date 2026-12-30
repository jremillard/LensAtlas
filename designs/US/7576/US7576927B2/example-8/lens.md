# Zoom lens, 8 elements, 6.62 to 31.92 mm, f/3.82 to 6.17

- lens: US7576927B2/example-8
- source: US7576927B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 31.92
- f_number: 3.82 to 6.17
- half_field_deg: 31.575 to 7.125
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.62 to
31.92 mm at f/3.82 to 6.17. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.82 | 31.575 | 1.08 | 16.18 | 3.37 | 4.47 |
| 2 | 14.38 | 5.23 | 15 | 4.6 | 8.04 | 9.15 | 6.07 |
| 3 | 31.92 | 6.17 | 7.125 | 10.35 | 1.25 | 13.36 | 10.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.07 | 2.85 | 1.497 / 81.54 | element 1, asphere |
| 2 | -31.995 | d2 | air | asphere |
| 3 | -15.391 | 0.79 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 6.717 | 1.51 | air | asphere |
| 5 | 13.743 | 1.68 | 1.92286 / 18.9 | element 3 |
| 6 | 45.153 | d6 | air |  |
| 7 | infinity | -0.2 | air | stop |
| 8 | 5.286 | 1.54 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -41.141 | 0.1 | air |  |
| 10 | 8.319 | 1.27 | 1.57099 / 50.8 | element 5 |
| 11 | 86.109 | 0.01 | 1.56384 / 60.67 | element 6 |
| 12 | 86.109 | 1.1 | 1.80518 / 25.42 | element 7 |
| 13 | 3.328 | d13 | air |  |
| 14 | 17.711 | 2.64 | 1.52542 / 55.78 | element 8, asphere |
| 15 | -18.916 | d15 | air |  |
| 16 | infinity | 0.81 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.57 | air |  |
| 18 | infinity | 0.47 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.954 | -3.2164E-05 | -1.17107E-06 | 3.37096E-08 | -3.95839E-10 |
| 2 | 1.852 | 2.70853E-06 | -3.24208E-07 | 2.39365E-09 | 4.18276E-09 |
| 3 | -1.337 | 1.53272E-04 | 3.75051E-06 | -2.58664E-07 | 4.18276E-09 |
| 4 | -1.391 | -2.69176E-05 | 3.0362E-05 | -1.45128E-06 | 2.37199E-08 |
| 8 | -0.615 | -2.41219E-04 | -1.54777E-05 | 4.02754E-06 | -2.74462E-07 |
| 14 | 1.437 | 1.74789E-05 | 4.967E-06 | -3.76911E-07 | 7.93541E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 14.38 | mm | 0.0575 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 31.92 | mm | 0.128 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
