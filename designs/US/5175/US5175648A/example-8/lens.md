# Zoom lens, 10 elements, 29.11 to 78.23 mm, f/3.28 to 7.65

- lens: US5175648A/example-8
- source: US5175648A
- example: Example 8 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.11 to 78.23
- f_number: 3.28 to 7.65
- half_field_deg: 36.62 to 15.46
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 29.11 to 78.23 mm at f/3.28 to 7.65, with a half field of 36.62 to
15.46 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 29.11 | 3.28 | 36.62 | 11.49 | 9.11 | 9.536035 |
| 2 | 48 | not given | not given | 6.33 | 4.92 | 24.5704 |
| 3 | 78.23 | 7.65 | 15.46 | 0.6 | 3.2 | 44.1351 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.613 | 1 | 1.7859 / 44.2 | element 1 |
| 2 | 66.558 | 0.5 | air |  |
| 3 | 32.12 | 1 | 1.7859 / 44.2 | element 2 |
| 4 | 16.301 | 1.5 | air |  |
| 5 | 19.591 | 4.4 | 1.74 / 28.3 | element 3 |
| 6 | 76.239 | d6 | air |  |
| 7 | 22.814 | 2.5 | 1.72 / 50.2 | element 4 |
| 8 | 82.056 | 1 | air |  |
| 9 | 32.032 | 1.5 | 1.492 / 57 | element 5 |
| 10 | 164.67 | 1 | air | asphere |
| 11 | 153.311 | 1.2 | 1.72825 / 28.5 | element 6 |
| 12 | 13.08 | 7.5 | 1.51633 / 64.1 | element 7 |
| 13 | -17.476 | d13 | air |  |
| 14 | -26.859 | 1.5 | 1.492 / 57 | element 8, asphere |
| 15 | -31.152 | 0.8 | air |  |
| 16 | 141.259 | 5 | 1.84666 / 25.4 | element 9 |
| 17 | -49.3 | 3.19 | air |  |
| 18 | -12.017 | 1.2 | 1.7725 / 49.6 | element 10 |
| 19 | 161.942 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | -0.092291 | 6.04108E-05 | 2.56893E-07 |
| 14 | -0.927832 | 5.82285E-05 | 4.62679E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.11 | mm | 0.116 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 48 | mm | 0.192 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 78.23 | mm | 0.313 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_1 and A_2 are the terms of 4th and 6th order; K is the conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
