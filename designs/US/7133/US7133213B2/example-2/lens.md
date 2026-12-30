# Zoom lens, 16 elements, 18.5 to 67.9 mm, f/3.6 to 4.6

- lens: US7133213B2/example-2
- source: US7133213B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 67.9
- f_number: 3.6 to 4.6
- half_field_deg: 38.4 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and one
aspheric surface. The focal length is 18.5 to 67.9 mm at f/3.6 to 4.6, with a half field of 38.4 to
11.6 degrees. The table gives 3 positions.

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
| 1 | 18.5 | 3.6 | 38.4 | 3.1 | 16.22 | 1.37 | 10.48 | 37.999513 |
| 2 | 35 | 4.2 | 21.7 | 16.19 | 8.31 | 6.84 | 5 | 43.487987 |
| 3 | 67.9 | 4.6 | 11.6 | 31.44 | 3.1 | 10.52 | 1.33 | 47.154416 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.3307 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 61.2506 | 6.6 | 1.6516 / 58.5 | element 2 |
| 3 | 11530.491 | 0.1 | air |  |
| 4 | 42.3132 | 5.3 | 1.713 / 53.9 | element 3 |
| 5 | 88.1999 | d5 | air |  |
| 6 | 178.2199 | 0.08 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 70.7402 | 1.2 | 1.804 / 46.6 | element 5 |
| 8 | 11.8297 | 5.5 | air |  |
| 9 | -25.0152 | 0.8 | 1.804 / 46.6 | element 6 |
| 10 | 62.6799 | 0.4 | air |  |
| 11 | 34.6949 | 4 | 1.79504 / 28.5 | element 7 |
| 12 | -21.9095 | 1 | air |  |
| 13 | -16.9368 | 0.9 | 1.804 / 46.6 | element 8 |
| 14 | -37.172 | d14 | air |  |
| 15 | 88.6663 | 1 | 1.8044 / 39.6 | element 9 |
| 16 | 16.5942 | 3.2 | 1.49782 / 82.6 | element 10 |
| 17 | -39.9382 | 0.1 | air |  |
| 18 | 19.4599 | 3.1 | 1.48749 / 70.5 | element 11 |
| 19 | -46.1789 | d19 | air |  |
| 20 | -68.6139 | 2.4 | 1.84666 / 23.8 | element 12 |
| 21 | -18.655 | 0.25 | air |  |
| 22 | -16.8011 | 1 | 1.83481 / 42.7 | element 13 |
| 23 | 88.2943 | d23 | air |  |
| 24 | -212.7464 | 4.8 | 1.49782 / 82.5 | element 14 |
| 25 | -17.5848 | 0.1 | air |  |
| 26 | 58.1044 | 4.4 | 1.49782 / 82.5 | element 15 |
| 27 | -30.0046 | 1.2 | air |  |
| 28 | -19.6715 | 1.1 | 1.80518 / 25.4 | element 16 |
| 29 | -48.4471 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.8114 | 2.9226E-05 | -9.0028E-08 | 4.1328E-10 | -6.8112E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 37.9995). The
  patent means something else, or the number was misread.
