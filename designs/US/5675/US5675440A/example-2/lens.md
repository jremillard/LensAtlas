# Zoom lens, 6 elements, 39.32 to 101.34 mm, f/4.66 to 9.21

- lens: US5675440A/example-2
- source: US5675440A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.32 to 101.34
- f_number: 4.66 to 9.21
- half_field_deg: 28.78 to 12.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Photographic lens". It has 6 elements and
2 aspheric surfaces. The focal length is 39.32 to 101.34 mm at f/4.66 to 9.21, with a half field of
28.78 to 12.03 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 |
|---|---|---|---|---|---|
| 1 | 39.32 | 4.66 | 28.78 | 16.823 | 8.465562 |
| 2 | 63.1 | 6.55 | 18.9 | 8.742 | 31.499285 |
| 3 | 101.34 | 9.21 | 12.03 | 3.7 | 68.536284 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.985 | 2 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 12.5295 | 7.181 | air |  |
| 3 | 49.6819 | 1.5 | 1.739998 / 28.29 | element 2 |
| 4 | 17.2812 | 8.636 | 1.571351 / 52.92 | element 3 |
| 5 | -15.418 | d5 | air |  |
| 6 | -39.7865 | 0.05 | 1.52288 / 52.5 | element 4, asphere |
| 7 | -80.004 | 3.5 | 1.575006 / 41.49 | element 5 |
| 8 | -27.3153 | 5.605 | air |  |
| 9 | -11.776 | 1.6 | 1.740999 / 52.65 | element 6 |
| 10 | -40.0269 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.191E-05 | -3.604E-07 | -1.6744E-09 | 2.4596E-14 |
| 6 | 0 | 4.5816E-05 | 1.7651E-07 | 1.2401E-09 | -4.7294E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.32 | mm | 0.157 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 63.1 | mm | 0.252 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 101.34 | mm | 0.405 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
