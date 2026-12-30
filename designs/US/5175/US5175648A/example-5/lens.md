# Zoom lens, 10 elements, 29.08 to 68.23 mm, f/3.28 to 6.84

- lens: US5175648A/example-5
- source: US5175648A
- example: Example 5 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.08 to 68.23
- f_number: 3.28 to 6.84
- half_field_deg: 36.64 to 17.59
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 29.08 to 68.23 mm at f/3.28 to 6.84, with a half field of 36.64 to
17.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 29.08 | 3.28 | 36.64 | 9.38 | 7.7 | 9.64 |
| 2 | 44.41 | not given | not given | 4.93 | 4.78 | 21.11 |
| 3 | 68.23 | 6.84 | 17.59 | 0.6 | 3.2 | 36.65 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -52.067 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 54.493 | 0.2 | air |  |
| 3 | 28.512 | 1 | 1.8061 / 40.9 | element 2 |
| 4 | 15.399 | 2.05 | air |  |
| 5 | 19.494 | 5 | 1.6727 / 32.1 | element 3 |
| 6 | 100.245 | d6 | air |  |
| 7 | 21.667 | 3.5 | 1.51633 / 64.1 | element 4 |
| 8 | -114.373 | 0.3 | air |  |
| 9 | 27.197 | 1.5 | 1.492 / 57 | element 5 |
| 10 | 32.606 | 1 | air | asphere |
| 11 | 73.592 | 1.93 | 1.72825 / 28.5 | element 6 |
| 12 | 15.834 | 6.62 | 1.51633 / 64.1 | element 7 |
| 13 | -18.405 | d13 | air |  |
| 14 | -34.369 | 1.5 | 1.492 / 57 | element 8, asphere |
| 15 | -38.834 | 1 | air |  |
| 16 | -477.751 | 5.5 | 1.76182 / 26.6 | element 9 |
| 17 | -34.486 | 3.4 | air |  |
| 18 | -11.326 | 1.2 | 1.804 / 46.6 | element 10 |
| 19 | -4438.286 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 8.14291 | 3.56765E-05 | 2.18286E-07 |
| 14 | -0.469015 | 5.85236E-05 | 4.36953E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.08 | mm | 0.116 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.64 | mm | 0.07 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 44.41 | mm | 0.178 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 21.11 | mm | 0.07 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 68.23 | mm | 0.273 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 36.65 | mm | 0.07 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_1 and A_2 are the terms of 4th and 6th order; K is the conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
