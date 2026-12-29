# Zoom lens, 5 elements, 39.33 to 67.55 mm, f/4.65 to 7.98

- lens: US5675440A/example-4
- source: US5675440A
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 67.55
- f_number: 4.65 to 7.98
- half_field_deg: 28.78 to 17.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Photographic lens". It has 5 elements and
2 aspheric surfaces. The focal length is 39.33 to 67.55 mm at f/4.65 to 7.98, with a half field of
28.78 to 17.73 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.65 | 28.78 | 11.049 | 11.874448 |
| 2 | 51.54 | 6.09 | 22.74 | 6.651 | 24.398318 |
| 3 | 67.55 | 7.98 | 17.73 | 3.293 | 40.821208 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.8475 | 2 | 1.52542 / 55.78 | element 1 |
| 2 | 32.0461 | 1.5 | air | asphere |
| 3 | 79.3507 | 1.45 | 1.60562 / 43.72 | element 2 |
| 4 | 9.9483 | 11.48 | 1.51633 / 64.15 | element 3 |
| 5 | -12.1817 | d5 | air |  |
| 6 | -66.9274 | 2 | 1.49241 / 57.66 | element 4, asphere |
| 7 | -49.6773 | 6.76 | air |  |
| 8 | -9.9388 | 1.5 | 1.51633 / 64.15 | element 5 |
| 9 | -43.5202 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 19.260857 | 6.07288E-05 | -7.86176E-07 | 4.70124E-08 | -8.83415E-10 |
| 6 | -52.709184 | 4.21345E-05 | 4.06479E-07 | 4.08721E-09 | 5.46995E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 51.54 | mm | 0.206 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
