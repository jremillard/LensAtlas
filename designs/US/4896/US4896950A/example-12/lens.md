# Zoom lens, 19 elements, 36 to 295 mm, f/4 to 5.6

- lens: US4896950A/example-12
- source: US4896950A
- example: Example 12 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 295
- f_number: 4 to 5.6
- half_field_deg: 31.5 to 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 19 elements with spherical surfaces only. The focal length is 36 to 295 mm at f/4 to 5.6, with a
half field of 31.5 to 4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d25 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4 | 31.5 | 2.27 | 41.4 | 5.78 | 31.64 | 73.28555 |
| 2 | 104.01 | not given | not given | 39.89 | 26.72 | 34.59 | 8.97 | 73.3274 |
| 3 | 295 | 5.6 | 4 | 64.98 | 6.82 | 53.8 | 3.97 | 73.40032 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.92 | 3.5 | 1.72047 / 34.7 | element 1 |
| 2 | 77.08 | 12 | 1.497 / 81.6 | element 2 |
| 3 | -297.09 | 0.1 | air |  |
| 4 | 62.79 | 7.5 | 1.497 / 81.6 | element 3 |
| 5 | 178.6 | d5 | air |  |
| 6 | 136.24 | 1.7 | 1.883 / 40.8 | element 4 |
| 7 | 24.1 | 7.5 | air |  |
| 8 | -67.64 | 2.8 | 1.84666 / 23.9 | element 5 |
| 9 | -47.25 | 1.5 | 1.883 / 40.8 | element 6 |
| 10 | 156.13 | 1.2 | air |  |
| 11 | 52.14 | 4.5 | 1.84666 / 23.9 | element 7 |
| 12 | -54.7 | 1.3 | air |  |
| 13 | -39.94 | 1.6 | 1.883 / 40.8 | element 8 |
| 14 | 552.72 | d14 | air |  |
| 15 | infinity | 0 | air | stop |
| 16 | 155.43 | 4 | 1.51633 / 64.1 | element 9 |
| 17 | -169.05 | 0.1 | air |  |
| 18 | 251.08 | 4 | 1.51633 / 64.1 | element 10 |
| 19 | -64.76 | 0.1 | air |  |
| 20 | 84.63 | 6 | 1.55963 / 61.2 | element 11 |
| 21 | -51.38 | 1.6 | 1.80518 / 25.4 | element 12 |
| 22 | -407.87 | d22 | air |  |
| 23 | -103.91 | 5 | 1.80518 / 25.4 | element 13 |
| 24 | -25.45 | 1.5 | 1.883 / 40.8 | element 14 |
| 25 | 266.57 | d25 | air |  |
| 26 | 433.02 | 1.8 | 1.72825 / 28.5 | element 15 |
| 27 | 91.39 | 9 | 1.618 / 63.4 | element 16 |
| 28 | -50.79 | 0.1 | air |  |
| 29 | 101.29 | 5 | 1.51633 / 64.1 | element 17 |
| 30 | -173.33 | 10 | air |  |
| 31 | -55.31 | 2.2 | 1.80518 / 25.4 | element 18 |
| 32 | -121.28 | 5 | 1.49388 / 66.1 | element 19 |
| 33 | -113.49 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 12 in text.md |
| f_3 | focal length | position 3 | 295 | mm | 1.18 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the third and the later values of a variable space on a line of their own, behind
  the index of the next glass or at the next surface. They were put back.
- Misprint: the table prints 77.8 for radius 2, with one decimal less than the others; a zero is
  lost. With 77.08 the image stays in one place (within 0.12 mm instead of 2.1 mm), and the first
  group has the focal length 120.0 that follows from the printed f1/fT = 0.407 (as printed 119.6).
- The table was read by an AI from the text of the patent and traced before it was taken.
