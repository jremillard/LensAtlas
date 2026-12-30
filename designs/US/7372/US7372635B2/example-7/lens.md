# Zoom lens, 10 elements, 6.843 to 19.573 mm, f/3.57 to 5.1

- lens: US7372635B2/example-7
- source: US7372635B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.843 to 19.573
- f_number: 3.57 to 5.1
- half_field_deg: 30.62 to 10.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Optical path bending type zoom lens system and
image taking apparatus including the same". It has 10 elements and 6 aspheric surfaces. The focal
length is 6.843 to 19.573 mm at f/3.57 to 5.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.843 | 3.57 | 30.62 | 0.5 | 6.55 | 7.56 | 2.02 | 1.92 | 2.21 |
| 2 | 11.61 | 4.27 | 17.88 | 3.73 | 3.28 | 4.67 | 4.98 | 2.33 | 1.77 |
| 3 | 19.573 | 5.1 | 10.74 | 6.08 | 1 | 0.7 | 8.88 | 2.39 | 1.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.393 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 9.887 | 1.5 | air |  |
| 3 | infinity | 7.2 | 1.68714 / 50.5 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | 16.86 | 2.3 | 1.77377 / 47.17 | element 2, asphere |
| 6 | -16.768 | d6 | air | asphere |
| 7 | infinity | 0.8 | 1.883 / 40.76 | element 3 |
| 8 | 22.13 | 0.7 | air |  |
| 9 | -15.823 | 0.8 | 1.883 / 40.76 | element 4 |
| 10 | 9.15 | 2 | 1.8081 / 22.76 | element 5 |
| 11 | -42.96 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.862 | 2.2 | 1.7433 / 49.33 | element 6, asphere |
| 14 | -34.207 | 0.2 | air | asphere |
| 15 | 6.561 | 4.01 | 1.51742 / 57.97 | element 7 |
| 16 | -124.699 | 0.8 | 1.92286 / 20.88 | element 8 |
| 17 | 4.4 | d17 | air |  |
| 18 | 55.334 | 0.8 | 1.84666 / 23.78 | element 9 |
| 19 | 23.823 | d19 | air |  |
| 20 | 10.738 | 2.8 | 1.497 / 81.54 | element 10, asphere |
| 21 | -11.748 | d21 | air | asphere |
| 22 | infinity | 0.88 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.89 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.93192E-04 | 4.10684E-06 | 1.77491E-10 | -1.05706E-08 |
| 6 | 0 | -1.4217E-04 | 4.60665E-06 | 7.02385E-10 | -1.05899E-08 |
| 13 | 0 | -1.95103E-07 | 2.19405E-05 | 2.23919E-07 | -8.90974E-09 |
| 14 | 0 | 1.85441E-04 | 3.01532E-05 | 1.73945E-10 | -5.9766E-11 |
| 20 | 0 | 8.16616E-04 | -4.47035E-05 | 2.00898E-06 | -1.52665E-08 |
| 21 | 0 | 1.52688E-03 | -6.57459E-05 | 2.10197E-06 | 1.60992E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.843 | mm | 0.0274 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 11.61 | mm | 0.0464 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 19.573 | mm | 0.0783 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
