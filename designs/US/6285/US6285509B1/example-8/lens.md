# Projection zoom lens for a liquid crystal projector, 13 elements, 48.12 to 62.27 mm, f/1.8 to 2.15

- lens: US6285509B1/example-8
- source: US6285509B1
- example: Example 8, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 48.12 to 62.27
- f_number: 1.8 to 2.15
- half_field_deg: 26.3 to 20.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a projector with liquid crystal panels, listed from the screen to the
panels. 13 elements (the glass block at the end stands for the prism that joins the three colors), 1
aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 48.12 | 1.8 | 26.3 | 14.63 | 8.78 | 12.87 | 1.18 | 16.9886 |
| 2 | 54.23 | not given | not given | 8.26 | 14.19 | 8.49 | 6.52 | 16.9848 |
| 3 | 62.27 | 2.15 | 20.9 | 1.89 | 22.5 | 1.97 | 11.09 | 16.9886 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.361 | 3 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 35.435 | 32.96 | air |  |
| 3 | -55.529 | 2.17 | 1.51633 / 64.1 | element 2 |
| 4 | 255.488 | 0 | air |  |
| 5 | 255.488 | 4.21 | 1.84666 / 23.8 | element 3 |
| 6 | -323.93 | d6 | air |  |
| 7 | 123.873 | 6.6 | 1.80610 / 40.9 | element 4 |
| 8 | -121.519 | 13.13 | air |  |
| 9 | 90.422 | 9.1 | 1.78590 / 44.2 | element 5 |
| 10 | -49.068 | 1.73 | 1.84666 / 23.8 | element 6 |
| 11 | 598.244 | d11 | air |  |
| 12 | -72.033 | 1.73 | 1.51633 / 64.1 | element 7 |
| 13 | 95.19 | 1.69 | air |  |
| 14 | -2351.11 | 2.7 | 1.69895 / 30.1 | element 8 |
| 15 | -200.332 | d15 | air |  |
| 16 | -348.649 | 2 | 1.80518 / 25.4 | element 9 |
| 17 | 111.501 | 2.89 | air |  |
| 18 | -254.358 | 6.07 | 1.69680 / 55.5 | element 10 |
| 19 | -49.217 | 2.73 | air |  |
| 20 | -43.515 | 2.6 | 1.74077 / 27.8 | element 11 |
| 21 | -76.412 | 3.64 | air |  |
| 22 | -3515.09 | 8.74 | 1.63854 / 55.4 | element 12 |
| 23 | -61.955 | d23 | air |  |
| 24 | 87.543 | 7.61 | 1.63854 / 55.4 | element 13 |
| 25 | -2406.365 | 14 | air |  |
| 26 | infinity | 45 | 1.51633 / 64.2 | filter or cover plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.000206975 | 1.20729E-06 | 7.18866E-11 | 5.2305E-15 | 4.08934E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.12 | mm | 0.1925 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 54.23 | mm | 0.2169 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 62.27 | mm | 0.2491 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints C = 718866E-11 for A6 of surface 1. The decimal point is lost: 7.18866E-11.
- The patent does not print the distance of the image. The last thickness is calculated: 16.989,
  16.985, 16.989 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
