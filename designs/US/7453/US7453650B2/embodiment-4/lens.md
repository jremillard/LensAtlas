# Zoom lens, 10 elements, 6.903 to 19.49 mm, f/3.5 to 5.13

- lens: US7453650B2/embodiment-4
- source: US7453650B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.903 to 19.49
- f_number: 3.5 to 5.13
- half_field_deg: 32.48 to 10.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and electronic imaging
apparatus having the same". It has 10 elements and 5 aspheric surfaces. The focal length is 6.903 to
19.49 mm at f/3.5 to 5.13, with a half field of 32.48 to 10.93 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.903 | 3.5 | 32.476 | 0.63 | 8.49 | 4.55 | 3.43 | 2.74 |
| 2 | 11.534 | 4.19 | 18.478 | 4.64 | 4.54 | 2.57 | 5.62 | 2.47 |
| 3 | 19.49 | 5.13 | 10.93 | 8.15 | 0.95 | 0.42 | 7.44 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -52.39 | 0.84 | 1.81186 / 25.72 | element 1 |
| 2 | 10.59 | 1.37 | air |  |
| 3 | infinity | 7.39 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.16 | air |  |
| 5 | 16.43 | 2.74 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -14.97 | d6 | air | asphere |
| 7 | -52.98 | 0.84 | 1.883 / 40.76 | element 3 |
| 8 | 32.48 | 0.63 | air |  |
| 9 | -17.46 | 0.84 | 1.883 / 40.76 | element 4 |
| 10 | 8.037 | 2.14 | 1.84666 / 23.78 | element 5 |
| 11 | -107 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.537 | 2.2 | 1.7432 / 49.34 | element 6, asphere |
| 14 | -32.87 | 0.21 | air | asphere |
| 15 | 8.885 | 2.44 | 1.69584 / 42.98 | element 7 |
| 16 | -46.5 | 0.84 | 1.84666 / 23.78 | element 8 |
| 17 | 4.558 | d17 | air |  |
| 18 | 190.7 | 0.84 | 1.84666 / 23.78 | element 9 |
| 19 | 24.18 | d19 | air |  |
| 20 | 11.54 | 2.2 | 1.497 / 81.54 | element 10, asphere |
| 21 | -26.42 | 2.33 | air |  |
| 22 | infinity | 0.93 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.94 | air |  |
| 24 | infinity | 0.53 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -6.27251E-05 | 4.81767E-06 | -2.76647E-07 | 8.86129E-09 |
| 6 | 0 | 2.76467E-05 | 4.35667E-06 | -2.30756E-07 | 7.75216E-09 |
| 13 | 0 | -1.48421E-05 | 3.02417E-05 | -1.6509E-06 | 1.59641E-07 |
| 14 | 0 | 4.5397E-04 | 4.70445E-05 | -3.48547E-06 | 3.17476E-07 |
| 20 | 0 | 4.00006E-05 | -1.9527E-05 | 1.789E-06 | -6.11181E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.903 | mm | 0.0276 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 11.534 | mm | 0.0461 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 19.49 | mm | 0.078 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
