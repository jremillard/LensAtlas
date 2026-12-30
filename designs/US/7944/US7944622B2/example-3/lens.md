# Zoom lens, 9 elements, 4.84 to 100.77 mm, f/3.6 to 8.16

- lens: US7944622B2/example-3
- source: US7944622B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.84 to 100.77
- f_number: 3.6 to 8.16
- half_field_deg: 42.42 to 2.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 8 aspheric surfaces. The focal length is 4.84 to 100.77 mm at
f/3.6 to 8.16, with a half field of 42.42 to 2.25 degrees. The table gives 5 positions.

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
| 1 | 4.84 | 3.6 | 42.42 | 0.06 | 14.64 | 3.65 | 4.28 |
| 2 | 9.46 | 4.82 | 22.1 | 5.04 | 10.8 | 9.57 | 3.96 |
| 3 | 19.43 | 5.12 | 11.2 | 11.53 | 8.5 | 15.61 | 3.11 |
| 4 | 38.31 | 5.6 | 5.76 | 16.83 | 5.21 | 19.6 | 5.09 |
| 5 | 100.77 | 8.16 | 2.25 | 21.12 | 1.27 | 24.62 | 1.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.985 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 28.243 | 0.05 | air |  |
| 3 | 21.248 | 4.08 | 1.7725 / 49.6 | element 2 |
| 4 | -116.425 | d4 | air | asphere |
| 5 | 165.072 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 7.304 | 2.03 | air | asphere |
| 7 | -91.81 | 1.91 | 1.94595 / 17.98 | element 4 |
| 8 | -10.823 | 0.8 | 1.83481 / 42.71 | element 5 |
| 9 | 17.995 | d9 | air | asphere |
| 10 | infinity | 0.3 | air | stop |
| 11 | 5.28 | 2.46 | 1.497 / 81.54 | element 6, asphere |
| 12 | -14.512 | 0.28 | air | asphere |
| 13 | 6.294 | 1.52 | 1.7725 / 49.6 | element 7 |
| 14 | 8.181 | 0.8 | 2.00068 / 25.47 | element 8 |
| 15 | 3.729 | d15 | air |  |
| 16 | 473.25 | 3.74 | 1.7433 / 49.33 | element 9, asphere |
| 17 | -11.842 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.654 | 1.17011E-05 | -1.96762E-09 | -8.17022E-12 | 5.12387E-15 |
| 5 | 0 | -8.24711E-05 | -2.76503E-06 | 2.27122E-07 | -3.15083E-09 |
| 6 | 0.787 | 6.34033E-05 | 1.04135E-05 | -1.27967E-06 | 4.22656E-08 |
| 9 | 0 | -5.37026E-04 | -1.90025E-05 | 2.82021E-06 | -1.02639E-07 |
| 11 | 0 | -4.84682E-04 | 1.18845E-05 | -1.28144E-06 | 4.10225E-07 |
| 12 | 0 | 8.84774E-04 | 3.84287E-05 | -4.12823E-06 | 8.33734E-07 |
| 16 | 0 | 9.93673E-21 | 1.56889E-05 | -2.27236E-07 | 6.3186E-10 |
| 17 | 0 | 9.0906E-05 | 1.6785E-05 | -2.4265E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.84 | mm | 0.0194 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 9.46 | mm | 0.0378 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 19.43 | mm | 0.0777 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 38.31 | mm | 0.153 | printed | lens table of Example 3 in text.md |
| f_5 | focal length | position 5 | 100.77 | mm | 0.403 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_5` (calculated 101.534). The
  patent means something else, or the number was misread.
