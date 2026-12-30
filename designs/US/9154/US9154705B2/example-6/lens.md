# Zoom lens, 16 elements, 4.61 to 99.52 mm, f/3.47 to 5.99

- lens: US9154705B2/example-6
- source: US9154705B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.61 to 99.52
- f_number: 3.47 to 5.99
- half_field_deg: 42.23 to 2.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 16 elements and 6 aspheric surfaces. The focal length is 4.61 to 99.52 mm at f/3.47 to
5.99, with a half field of 42.23 to 2.19 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.61 | 3.47 | 42.235 | 0.8 | 41.09 | 5.49 | 2.81 | 6.11 |
| 2 | 35.74 | not given | not given | 44.49 | 11.96 | 19.65 | 4.3 | 4.55 |
| 3 | 276.93 | not given | not given | 70.96 | 2 | 18.38 | 16.5 | 2.64 |
| 4 | 12.84 | not given | not given | 19.5 | 20.03 | 12.13 | 4.03 | 5.62 |
| 5 | 99.52 | 5.99 | 2.195 | 61.22 | 7.79 | 22.96 | 8.07 | 2.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.38 | 1.4 | 1.83481 / 42.73 | element 1 |
| 2 | 48.58 | 0.01 | 1.56384 / 60.67 | element 2 |
| 3 | 48.58 | 6.34 | 1.497 / 81.54 | element 3 |
| 4 | -289.655 | 0.25 | air |  |
| 5 | 45.923 | 5.24 | 1.497 / 81.54 | element 4 |
| 6 | 379.192 | d6 | air |  |
| 7 | 87.031 | 0.8 | 1.883 / 40.76 | element 5 |
| 8 | 10.488 | 4.69 | air |  |
| 9 | -17.936 | 0.8 | 1.74156 / 49.21 | element 6, asphere |
| 10 | 48.262 | 0.64 | air | asphere |
| 11 | 23.67 | 2.79 | 1.92286 / 18.9 | element 7 |
| 12 | -56.408 | 0.01 | 1.56384 / 60.67 | element 8 |
| 13 | -56.408 | 0.75 | 1.83481 / 42.73 | element 9 |
| 14 | 56.408 | d14 | air |  |
| 15 | infinity | 0.3 | air | stop |
| 16 | 9.997 | 3 | 1.58233 / 59.3 | element 10, asphere |
| 17 | -34.748 | 0.89 | air | asphere |
| 18 | 16.634 | 1.8 | 1.51633 / 64.14 | element 11 |
| 19 | 157.604 | 0.01 | 1.56384 / 60.67 | element 12 |
| 20 | 157.604 | 0.75 | 1.90366 / 31.32 | element 13 |
| 21 | 9.199 | 1.5 | air |  |
| 22 | 19.201 | 1.9 | 1.497 / 81.54 | element 14 |
| 23 | -25.214 | d23 | air |  |
| 24 | -28.386 | 0.8 | 1.51633 / 64.14 | element 15 |
| 25 | 12.361 | d25 | air |  |
| 26 | 35.139 | 3.5 | 1.53071 / 55.69 | element 16, asphere |
| 27 | -10.639 | d27 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.53 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -3.12515E-07 | 6.88464E-09 | -1.77164E-08 |
| 10 | 0 | 4.8109E-06 | 3.0724E-07 | -1.77164E-08 |
| 16 | 0 | -1.07188E-04 | -5.71821E-07 | -1.77164E-08 |
| 17 | 0 | 6.75659E-05 | -6.82365E-07 | -6.1027E-09 |
| 26 | 0 | -1.10886E-04 | 1.72193E-07 | 0 |
| 27 | 0 | 1.80535E-04 | 1.72193E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 35.74 | mm | 0.143 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 276.93 | mm | 1.11 | printed | lens table of Example 6 in text.md |
| f_4 | focal length | position 4 | 12.84 | mm | 0.0514 | printed | lens table of Example 6 in text.md |
| f_5 | focal length | position 5 | 99.52 | mm | 0.398 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 278.061). The
  patent means something else, or the number was misread.
