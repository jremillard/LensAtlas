# Zoom lens, 17 elements, 18.5 to 68.9 mm, f/3.6 to 4.7

- lens: US7133213B2/example-5
- source: US7133213B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 68.9
- f_number: 3.6 to 4.7
- half_field_deg: 38.65 to 11.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements and one
aspheric surface. The focal length is 18.5 to 68.9 mm at f/3.6 to 4.7, with a half field of 38.65 to
11.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 38.65 | 2.44 | 16.33 | 1.93 | 13.29 | 39.007689 |
| 2 | 35 | 4.2 | 21.55 | 13.41 | 7.08 | 9.34 | 5.88 | 46.414789 |
| 3 | 68.9 | 4.7 | 11.25 | 30.91 | 2 | 14.17 | 1.04 | 51.236201 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 284.1586 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 68.8089 | 7.15 | 1.6516 / 58.5 | element 2 |
| 3 | -328.3989 | 0.1 | air |  |
| 4 | 47.8822 | 4.8 | 1.804 / 46.6 | element 3 |
| 5 | 106.2469 | d5 | air |  |
| 6 | 88.4245 | 0.05 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 82.4371 | 1.2 | 1.804 / 46.6 | element 5 |
| 8 | 12.3994 | 5.55 | air |  |
| 9 | -36.9229 | 1 | 1.804 / 46.6 | element 6 |
| 10 | 28.8217 | 0.1 | air |  |
| 11 | 23.3428 | 4.5 | 1.80518 / 25.4 | element 7 |
| 12 | -83.4963 | 0.6 | air |  |
| 13 | -40.661 | 1.8 | 1.7725 / 49.6 | element 8 |
| 14 | -58.6668 | d14 | air |  |
| 15 | 62.8676 | 3.05 | 1.5168 / 64.1 | element 9 |
| 16 | -14.2857 | 0.8 | 1.80518 / 25.4 | element 10 |
| 17 | -22.4038 | 0.1 | air |  |
| 18 | 28.5651 | 3.1 | 1.5168 / 64.1 | element 11 |
| 19 | 151.4959 | d19 | air |  |
| 20 | -58.9618 | 3.35 | 1.7552 / 27.5 | element 12 |
| 21 | -14.0975 | 0.8 | 1.804 / 46.6 | element 13 |
| 22 | 95.9452 | d22 | air |  |
| 23 | 181.0203 | 0.8 | 1.7725 / 49.6 | element 14 |
| 24 | 58.9407 | 1.05 | air |  |
| 25 | 393.2129 | 4.55 | 1.60311 / 60.7 | element 15 |
| 26 | -25.9096 | 0.1 | air |  |
| 27 | 59.1555 | 6.65 | 1.6516 / 58.5 | element 16 |
| 28 | -23.7409 | 1 | 1.84666 / 23.8 | element 17 |
| 29 | -91.895 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | 7.9215E-06 | -2.5717E-08 | -2.107E-11 | 3.3289E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 68.9 | mm | 0.276 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 39.0077). The
  patent means something else, or the number was misread.
