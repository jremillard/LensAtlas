# Zoom lens, 14 elements, 5.15 to 102.29 mm, f/2.86 to 4.76

- lens: US8228614B2/example-2
- source: US8228614B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 102.29
- f_number: 2.86 to 4.76
- half_field_deg: 36.64 to 2.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the zoom lens". It has 14 elements and 2 aspheric surfaces. The focal length is 5.15 to 102.29 mm at
f/2.86 to 4.76, with a half field of 36.64 to 2.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d22 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.86 | 36.64 | 0.8 | 37.57 | 7.02 | 7.97 |
| 2 | 40.28 | 4.22 | 5.43 | 32.05 | 3.25 | 10.12 | 20.88 |
| 3 | 102.29 | 4.76 | 2.14 | 45.84 | 1.93 | 25.61 | 7.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.716 | 1.85 | 2.106 / 17.1 | element 1 |
| 2 | 47.945 | 5.6 | 1.48749 / 70.2 | element 2 |
| 3 | -1077.959 | 0.1 | air |  |
| 4 | 41.838 | 1.53 | 1.89 / 19.2 | element 3 |
| 5 | 46.404 | 3.5 | 1.6968 / 55.5 | element 4 |
| 6 | 100.111 | d6 | air |  |
| 7 | 54.779 | 1.05 | 1.883 / 40.8 | element 5 |
| 8 | 9.394 | 3.47 | air |  |
| 9 | 86.358 | 1.05 | 1.883 / 40.8 | element 6 |
| 10 | 16.999 | 2.7 | air |  |
| 11 | -55.952 | 0.8 | 1.7725 / 49.6 | element 7 |
| 12 | 107.507 | 0.1 | air |  |
| 13 | 21.075 | 2.3 | 1.92286 / 18.9 | element 8 |
| 14 | 243.507 | d14 | air |  |
| 15 | infinity | 0.55 | air | stop |
| 16 | 9.97 | 3.14 | 1.8061 / 40.9 | element 9, asphere |
| 17 | 48.526 | 1 | air |  |
| 18 | 15.186 | 1.05 | 1.84666 / 23.8 | element 10 |
| 19 | 9.515 | 0.8 | air |  |
| 20 | 17.42 | 0.5 | 2.0033 / 28.3 | element 11 |
| 21 | 6.258 | 2.71 | 1.65844 / 50.9 | element 12 |
| 22 | -151.147 | d22 | air |  |
| 23 | 27.585 | 2 | 1.6779 / 55.3 | element 13, asphere |
| 24 | -31.81 | 0.6 | 1.69895 / 30.1 | element 14 |
| 25 | -137.046 | d25 | air |  |
| 26 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 |
|---|---|---|---|---|
| 16 | 0.0200153 | -6.6214E-05 | -4.2885E-07 | -1.50356E-10 |
| 23 | -0.449227 | -1.50742E-06 | -4.08979E-08 | -4.58824E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 40.28 | mm | 0.161 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 102.29 | mm | 0.409 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 102.799). The
  patent means something else, or the number was misread.
