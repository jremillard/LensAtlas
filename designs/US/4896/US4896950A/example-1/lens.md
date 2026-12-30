# Zoom lens, 16 elements, 36.7 to 349.1 mm, f/4 to 5.6

- lens: US4896950A/example-1
- source: US4896950A
- example: Example 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.7 to 349.1
- f_number: 4 to 5.6
- half_field_deg: 30.45 to 3.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 16 elements with spherical surfaces only. The focal length is 36.7 to 349.1 mm at f/4 to 5.6,
with a half field of 30.45 to 3.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d22 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36.7 | 4 | 30.45 | 1.65 | 64.29 | 7.7 | 7.67 | 50.85 | 54.92388 |
| 2 | 108.32 | not given | not given | 54.33 | 9.19 | 30.12 | 32.1 | 32.63 | 54.93027 |
| 3 | 349.1 | 5.6 | 3.55 | 81.65 | 1.73 | 4.98 | 69.62 | 22.18 | 54.93654 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.7 | 4.05 | 1.80518 / 25.4 | element 1 |
| 2 | 86 | 13 | 1.497 / 81.6 | element 2 |
| 3 | -1381.92 | 0.1 | air |  |
| 4 | 81.46 | 7.5 | 1.497 / 81.6 | element 3 |
| 5 | 147.57 | d5 | air |  |
| 6 | 244.2 | 2.3 | 1.883 / 40.8 | element 4 |
| 7 | 35.02 | 8.5 | air |  |
| 8 | -81.71 | 1.8 | 1.883 / 40.8 | element 5 |
| 9 | 70.69 | 2 | air |  |
| 10 | 62.94 | 8 | 1.84666 / 23.9 | element 6 |
| 11 | -45.92 | 1.7 | air |  |
| 12 | -39.35 | 1.7 | 1.883 / 40.8 | element 7 |
| 13 | -1962.06 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 460.89 | 4.5 | 1.48749 / 70.2 | element 8 |
| 16 | -77.79 | 0.1 | air |  |
| 17 | 52.92 | 4 | 1.48749 / 70.2 | element 9 |
| 18 | 308.92 | 0.2 | air |  |
| 19 | 61.67 | 2 | 1.84666 / 23.9 | element 10 |
| 20 | 35.97 | 3 | air |  |
| 21 | 42.64 | 6 | 1.48749 / 70.2 | element 11 |
| 22 | -184.28 | d22 | air |  |
| 23 | -175.69 | 4 | 1.76182 / 26.6 | element 12 |
| 24 | -55 | 2 | 1.83481 / 42.7 | element 13 |
| 25 | 314.96 | d25 | air |  |
| 26 | -238.47 | 7 | 1.51633 / 64.1 | element 14 |
| 27 | -39 | 0.1 | air |  |
| 28 | 166.93 | 5 | 1.51118 / 51 | element 15 |
| 29 | -138.51 | 3.99 | air |  |
| 30 | -38.85 | 2 | 1.801 / 35 | element 16 |
| 31 | -89.67 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.7 | mm | 0.147 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 349.1 | mm | 1.4 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading of the table prints 36.5 mm for the shortest focal length, table 1 of the patent 36.7
  and 349.1. The numbers of the table give 36.79 and 349.31.
- The table was read by an AI from the text of the patent and traced before it was taken.
