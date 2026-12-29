# Wide-angle lens, 12 elements, 100 mm, f/3.5

- lens: US5844729A/table-3
- source: US5844729A
- example: Table 3, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Wide angle photographic lens". It has 12
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 55
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 981.73 | 11.76 | 1.694 / 56.3 | element 1, conic |
| 2 | 61.66 | 60.13 | air | conic |
| 3 | 208.92 | 124.19 | 1.6727 / 32.2 | element 2, conic |
| 4 | -186.82 | 6.53 | 1.84042 / 43.3 | element 3 |
| 5 | 42.28 | 37.9 | 1.86994 / 39.8 | element 4 |
| 6 | 38376 | 0.65 | air |  |
| 7 | 139.32 | 37.52 | 1.5168 / 64.1 | element 5 |
| 8 | -70.18 | 6.54 | 1.78791 / 47.5 | element 6 |
| 9 | -288.2 | 3.27 | air |  |
| 10 | infinity | 22.34 | air | stop |
| 11 | -126.04 | 26.04 | 1.5168 / 64.7 | element 7 |
| 12 | -46.85 | 5.23 | 1.80411 / 46.5 | element 8 |
| 13 | -76.22 | 0.65 | air |  |
| 14 | 4366.4 | 21.57 | 1.56384 / 60.7 | element 9 |
| 15 | -131.52 | 5.23 | 1.86994 / 39.8 | element 10 |
| 16 | 192.24 | 35.95 | 1.4645 / 65.8 | element 11 |
| 17 | -106.6 | 0.65 | air |  |
| 18 | infinity | 24.84 | 1.56384 / 60.7 | element 12 |
| 19 | -198.5 | 245.884087 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.95 |
| 2 | -0.95 |
| 3 | -0.95 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 245.9 | mm | 0.984 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
