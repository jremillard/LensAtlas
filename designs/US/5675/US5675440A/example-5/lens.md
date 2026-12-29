# Zoom lens, 7 elements, 39.23 to 76.77 mm, f/4.64 to 6.62

- lens: US5675440A/example-5
- source: US5675440A
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.23 to 76.77
- f_number: 4.64 to 6.62
- half_field_deg: 28.84 to 15.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Photographic lens". It has 7 elements and
one aspheric surface. The focal length is 39.23 to 76.77 mm at f/4.64 to 6.62, with a half field of
28.84 to 15.71 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.23 | 4.64 | 28.84 | 16.063 | 7.202649 |
| 2 | 54.89 | 5.55 | 21.48 | 8.906 | 22.864746 |
| 3 | 76.77 | 6.62 | 15.71 | 3.796 | 44.748816 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.8827 | 2.6 | 1.712995 / 53.84 | element 1 |
| 2 | 73.1426 | 1.5 | air |  |
| 3 | -22.9152 | 1.02 | 1.834 / 37.16 | element 2 |
| 4 | 33.7761 | 2.15 | air |  |
| 5 | 152.7442 | 5.3 | 1.583126 / 59.36 | element 3 |
| 6 | -19.4743 | 0.15 | air |  |
| 7 | 64.1264 | 2.61 | 1.52542 / 55.78 | element 4 |
| 8 | -34.7668 | d8 | air | asphere |
| 9 | -354.7373 | 3.1 | 1.531717 / 48.9 | element 5 |
| 10 | -22.9722 | 0.9 | air |  |
| 11 | -49.5803 | 1.26 | 1.772499 / 49.66 | element 6 |
| 12 | 130.0028 | 5 | air |  |
| 13 | -14.6559 | 1.62 | 1.729157 / 54.68 | element 7 |
| 14 | -46.218 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 4.19995E-06 | -2.82002E-08 | 3.25083E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.23 | mm | 0.157 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 54.89 | mm | 0.22 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 76.77 | mm | 0.307 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
