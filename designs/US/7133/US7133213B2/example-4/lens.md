# Zoom lens, 16 elements, 18.5 to 67.9 mm, f/3.6 to 4.6

- lens: US7133213B2/example-4
- source: US7133213B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 67.9
- f_number: 3.6 to 4.6
- half_field_deg: 38.65 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and one
aspheric surface. The focal length is 18.5 to 67.9 mm at f/3.6 to 4.6, with a half field of 38.65 to
11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 38.65 | 2 | 12.79 | 1 | 12.12 | 38.521721 |
| 2 | 35 | 4.1 | 21.7 | 13.27 | 6.6 | 7.43 | 5.69 | 44.955381 |
| 3 | 67.9 | 4.6 | 11.5 | 27.99 | 2.75 | 11.52 | 1.6 | 49.040478 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.2364 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 62.8398 | 6.4 | 1.713 / 53.9 | element 2 |
| 3 | -1406.5626 | 0.1 | air |  |
| 4 | 39.3712 | 5 | 1.713 / 53.9 | element 3 |
| 5 | 79.72 | d5 | air |  |
| 6 | 60.3132 | 0.05 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 52.8688 | 1.2 | 1.83481 / 42.7 | element 5 |
| 8 | 10.8038 | 5.35 | air |  |
| 9 | -33.5317 | 0.8 | 1.83481 / 42.7 | element 6 |
| 10 | 31.7747 | 0.1 | air |  |
| 11 | 22.1158 | 6.65 | 1.84666 / 23.8 | element 7 |
| 12 | -24.7341 | 0.65 | air |  |
| 13 | -18.7145 | 0.9 | 1.83481 / 42.7 | element 8 |
| 14 | -96.7465 | d14 | air |  |
| 15 | 77.5773 | 1 | 1.84666 / 23.8 | element 9 |
| 16 | 22.8979 | 3.1 | 1.49782 / 82.6 | element 10 |
| 17 | -29.3394 | 0.1 | air |  |
| 18 | 21.6214 | 3 | 1.48749 / 70.2 | element 11 |
| 19 | -65.7425 | d19 | air |  |
| 20 | -66.6153 | 2.6 | 1.84666 / 23.8 | element 12 |
| 21 | -18.7149 | 0.25 | air |  |
| 22 | -17.0173 | 1 | 1.83481 / 42.7 | element 13 |
| 23 | 78.1841 | d23 | air |  |
| 24 | -238.6949 | 4 | 1.60311 / 60.7 | element 14 |
| 25 | -20.3768 | 0.1 | air |  |
| 26 | 61.8499 | 3.95 | 1.60311 / 60.7 | element 15 |
| 27 | -36.7762 | 1.05 | air |  |
| 28 | -23.617 | 1.1 | 1.80518 / 25.4 | element 16 |
| 29 | -88.5913 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.8114 | 1.2672E-05 | -3.8269E-08 | 9.8377E-11 | -7.3351E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 38.5217). The
  patent means something else, or the number was misread.
