# Zoom lens, 16 elements, 18.5 to 67.9 mm, f/3.6 to 4.7

- lens: US7133213B2/example-6
- source: US7133213B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 67.9
- f_number: 3.6 to 4.7
- half_field_deg: 38.3 to 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and one
aspheric surface. The focal length is 18.5 to 67.9 mm at f/3.6 to 4.7, with a half field of 38.3 to
11.55 degrees. The table gives 3 positions.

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
| 1 | 18.5 | 3.6 | 38.3 | 2.01 | 14.3 | 0.99 | 11.86 | 38.483471 |
| 2 | 35 | 4.2 | 21.65 | 13.67 | 7.27 | 7.39 | 5.46 | 44.954057 |
| 3 | 67.9 | 4.7 | 11.55 | 29.54 | 2.98 | 11.29 | 1.56 | 48.85777 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.3025 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 64.0775 | 6.3 | 1.6516 / 58.5 | element 2 |
| 3 | -866.396 | 0.1 | air |  |
| 4 | 40.323 | 5.1 | 1.713 / 53.9 | element 3 |
| 5 | 76.7157 | d5 | air |  |
| 6 | 101.5185 | 0.05 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 63.6067 | 1.2 | 1.83481 / 42.7 | element 5 |
| 8 | 11.1203 | 5.75 | air |  |
| 9 | -30.7891 | 0.8 | 1.83481 / 42.7 | element 6 |
| 10 | 39.3762 | 0.1 | air |  |
| 11 | 26.2881 | 4.1 | 1.84666 / 23.8 | element 7 |
| 12 | -27.5261 | 1.3 | air |  |
| 13 | -17.861 | 0.9 | 1.83481 / 42.7 | element 8 |
| 14 | -36.3504 | d14 | air |  |
| 15 | 66.0776 | 1 | 1.84666 / 23.8 | element 9 |
| 16 | 24.193 | 3 | 1.49782 / 82.5 | element 10 |
| 17 | -33.5672 | 0.1 | air |  |
| 18 | 22.5321 | 2.8 | 1.48749 / 70.2 | element 11 |
| 19 | -89.0254 | d19 | air |  |
| 20 | -90.3887 | 2.6 | 1.84666 / 23.8 | element 12 |
| 21 | -20.1007 | 0.25 | air |  |
| 22 | -17.9853 | 1 | 1.83481 / 42.7 | element 13 |
| 23 | 61.9801 | d23 | air |  |
| 24 | -3844.0063 | 4.4 | 1.49782 / 82.5 | element 14 |
| 25 | -19.1035 | 0.1 | air |  |
| 26 | 62.3257 | 3.85 | 1.60311 / 60.7 | element 15 |
| 27 | -39.2402 | 1.2 | air |  |
| 28 | -23.4964 | 1.1 | 1.80518 / 25.4 | element 16 |
| 29 | -66.1545 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.8114 | 2.7636E-05 | -7.0377E-08 | 1.9801E-10 | -1.172E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 38.4835). The
  patent means something else, or the number was misread.
