# Zoom lens, 16 elements, 18.5 to 67.9 mm, f/3.7 to 4.7

- lens: US7133213B2/example-3
- source: US7133213B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 67.9
- f_number: 3.7 to 4.7
- half_field_deg: 38.4 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and one
aspheric surface. The focal length is 18.5 to 67.9 mm at f/3.7 to 4.7, with a half field of 38.4 to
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
| 1 | 18.5 | 3.7 | 38.4 | 2.42 | 14.72 | 1.04 | 12.7 | 38.515495 |
| 2 | 35 | 4.1 | 21.75 | 15.95 | 7.29 | 7.02 | 6.72 | 44.495725 |
| 3 | 67.9 | 4.7 | 11.6 | 30.2 | 2.36 | 12.17 | 1.57 | 49.645061 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.1817 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 59.546 | 6.2 | 1.6516 / 58.5 | element 2 |
| 3 | 852.0459 | 0.1 | air |  |
| 4 | 41.1615 | 4.8 | 1.713 / 53.9 | element 3 |
| 5 | 80.97 | d5 | air |  |
| 6 | 88.1502 | 0.05 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 57.9329 | 1.2 | 1.804 / 46.6 | element 5 |
| 8 | 10.9809 | 5.45 | air |  |
| 9 | -33.5744 | 0.8 | 1.804 / 46.6 | element 6 |
| 10 | 33.4124 | 0.2 | air |  |
| 11 | 25.471 | 4.4 | 1.84666 / 23.8 | element 7 |
| 12 | -48.5255 | 2 | air |  |
| 13 | -16.8318 | 0.9 | 1.804 / 46.6 | element 8 |
| 14 | -22.7161 | d14 | air |  |
| 15 | 104.5443 | 1 | 1.84666 / 23.8 | element 9 |
| 16 | 27.9277 | 2.8 | 1.49782 / 82.6 | element 10 |
| 17 | -31.4669 | 0.1 | air |  |
| 18 | 22.0926 | 2.7 | 1.48749 / 70.2 | element 11 |
| 19 | -112.7613 | d19 | air |  |
| 20 | -103.5999 | 2.6 | 1.84666 / 23.8 | element 12 |
| 21 | -20.1869 | 0.25 | air |  |
| 22 | -18.0994 | 1 | 1.83481 / 42.7 | element 13 |
| 23 | 67.0711 | d23 | air |  |
| 24 | -548.6588 | 4.2 | 1.49782 / 82.5 | element 14 |
| 25 | -19.5753 | 0.1 | air |  |
| 26 | 55.4155 | 4 | 1.49782 / 82.5 | element 15 |
| 27 | -40.0896 | 1.3 | air |  |
| 28 | -22.7796 | 1.1 | 1.80518 / 25.4 | element 16 |
| 29 | -45.7948 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.8114 | 2.9188E-05 | -7.1082E-08 | 1.3891E-10 | 1.3642E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 38.5155). The
  patent means something else, or the number was misread.
