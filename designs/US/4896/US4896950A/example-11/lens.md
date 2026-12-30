# Zoom lens, 19 elements, 36 to 295 mm, f/4 to 5.6

- lens: US4896950A/example-11
- source: US4896950A
- example: Example 11 in text.md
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
| 1 | 36 | 4 | 31.5 | 1.35 | 33.6 | 6.92 | 34.45 | 74.64601 |
| 2 | 107.46 | not given | not given | 36.55 | 21.79 | 43.88 | 11.05 | 74.20271 |
| 3 | 295 | 5.6 | 4 | 60.01 | 8.61 | 68.52 | 0.03 | 74.15276 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.55 | 3.6 | 1.72047 / 34.7 | element 1 |
| 2 | 73.29 | 12 | 1.497 / 81.6 | element 2 |
| 3 | -246.64 | 0.1 | air |  |
| 4 | 59.42 | 7.4 | 1.497 / 81.6 | element 3 |
| 5 | 141.23 | d5 | air |  |
| 6 | 121.18 | 1.7 | 1.883 / 40.8 | element 4 |
| 7 | 23.5 | 6.8 | air |  |
| 8 | -58.57 | 2.4 | 1.84666 / 23.9 | element 5 |
| 9 | -33.14 | 1.5 | 1.883 / 40.8 | element 6 |
| 10 | 130.98 | 1.05 | air |  |
| 11 | 53.52 | 4 | 1.84666 / 23.9 | element 7 |
| 12 | -56.65 | 1.2 | air |  |
| 13 | -36.88 | 1.5 | 1.883 / 40.8 | element 8 |
| 14 | 1952.54 | d14 | air |  |
| 15 | infinity | 0 | air | stop |
| 16 | 212.18 | 3.6 | 1.51633 / 64.1 | element 9 |
| 17 | -89.3 | 0.1 | air |  |
| 18 | 280.09 | 3.6 | 1.51633 / 64.1 | element 10 |
| 19 | -63.2 | 0.1 | air |  |
| 20 | 99.35 | 5.6 | 1.55963 / 61.2 | element 11 |
| 21 | -46.35 | 1.6 | 1.80518 / 25.4 | element 12 |
| 22 | -198.45 | d22 | air |  |
| 23 | -93.3 | 4.5 | 1.80518 / 25.4 | element 13 |
| 24 | -25.74 | 1.5 | 1.883 / 40.8 | element 14 |
| 25 | 344.44 | d25 | air |  |
| 26 | 1402.95 | 2 | 1.72825 / 28.5 | element 15 |
| 27 | 101.24 | 11.5 | 1.618 / 63.4 | element 16 |
| 28 | -51.31 | 0.1 | air |  |
| 29 | 104.12 | 7 | 1.51633 / 64.1 | element 17 |
| 30 | -167.55 | 10 | air |  |
| 31 | -54.92 | 2.5 | 1.80518 / 25.4 | element 18 |
| 32 | -113.69 | 5.5 | 1.49388 / 66.1 | element 19 |
| 33 | -87.57 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 3 | printed | Example 11 in text.md |
| f_3 | focal length | position 3 | 295 | mm | 3 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the third and the later values of a variable space on a line of their own, behind
  the index of the next glass or at the next surface. They were put back. The long focal length
  comes out as 292.8 instead of 295 mm and the image moves by 0.5 mm between the positions, so one
  of the printed numbers may be slightly wrong. No single change repairs it; the numbers are left as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
