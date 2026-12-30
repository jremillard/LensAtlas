# Zoom lens, 11 elements, 5.13 to 24.367 mm, f/3.99 to 5.97

- lens: US8199412B2/example-9
- source: US8199412B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.13 to 24.367
- f_number: 3.99 to 5.97
- half_field_deg: 37.64 to 8.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 8 aspheric surfaces. The focal length is 5.13 to 24.367 mm at
f/3.99 to 5.97, with a half field of 37.64 to 8.62 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.99 | 37.64 | 1.05 | 8.13 | 9.29 | 2.37 | 3.1 |
| 2 | 6.9 | not given | 29.135 | 2.58 | 6.6 | 7.76 | 4.12 | 2.88 |
| 3 | 10.69 | not given | 18.765 | 5.31 | 3.87 | 6.34 | 5.17 | 3.24 |
| 4 | 16.97 | not given | 12.11 | 7.19 | 1.99 | 3.81 | 7.91 | 3.04 |
| 5 | 24.367 | 5.97 | 8.625 | 8.23 | 0.95 | 0.95 | 10.15 | 3.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.014 | 0.7 | 2.00069 / 25.46 | element 1 |
| 2 | 10.323 | 2.53 | air |  |
| 3 | infinity | 8.17 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.542 | 2.63 | 1.693 / 53.14 | element 2, asphere |
| 6 | -12.531 | -0.5 | air | asphere |
| 7 | infinity | d7 | air |  |
| 8 | -16.351 | 0.7 | 1.74283 / 49.33 | element 3, asphere |
| 9 | 33.515 | 0.68 | air | asphere |
| 10 | -20.071 | 1.76 | 1.92286 / 20.88 | element 4 |
| 11 | -7.259 | 0.5 | 1.883 / 40.76 | element 5 |
| 12 | 199.895 | d12 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 7.7 | 3.08 | 1.4965 / 81.61 | element 6 |
| 15 | -27.933 | 0.2 | air |  |
| 16 | 7.345 | 3.02 | 1.53071 / 55.6 | element 7, asphere |
| 17 | -11.012 | 0.5 | 1.63387 / 23.38 | element 8 |
| 18 | -15.402 | 0.59 | air | asphere |
| 19 | -278.085 | 0.5 | 1.90366 / 31.32 | element 9 |
| 20 | 4.12 | 1.98 | 1.48749 / 70.23 | element 10 |
| 21 | 5.127 | d21 | air |  |
| 22 | 20.731 | 2.14 | 1.53071 / 55.6 | element 11, asphere |
| 23 | -24.244 | d23 | air | asphere |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.65625E-05 | 1.30172E-08 | -5.35337E-08 | 3.11741E-10 |
| 6 | 0 | 1.32054E-04 | -4.27951E-07 | -3.41025E-08 | 1.56271E-10 |
| 8 | 0 | -1.29445E-04 | -7.10191E-06 | 1.17172E-06 | -5.62911E-08 |
| 9 | 0 | -3.20686E-04 | 3.28251E-06 | 6.14341E-07 | -6.44199E-08 |
| 16 | 0 | -6.00887E-04 | -2.21356E-05 | -3.68538E-07 | -4.2228E-08 |
| 18 | 0 | 2.68063E-04 | -3.23828E-05 | -1.50099E-07 | 2.7261E-09 |
| 22 | 0 | -1.43533E-04 | 1.54852E-05 | -4.32164E-06 | 1.72972E-07 |
| 23 | 0 | -6.53028E-05 | -2.30742E-06 | -3.14689E-06 | 1.36412E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 6.9 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 10.69 | mm | 0.0428 | printed | lens table of Example 9 in text.md |
| f_4 | focal length | position 4 | 16.97 | mm | 0.0679 | printed | lens table of Example 9 in text.md |
| f_5 | focal length | position 5 | 24.367 | mm | 0.0975 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 6.96364). The
  patent means something else, or the number was misread.
