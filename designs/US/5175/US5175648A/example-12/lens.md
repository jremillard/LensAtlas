# Zoom lens, 10 elements, 29.03 to 78 mm, f/3.2 to 7.73

- lens: US5175648A/example-12
- source: US5175648A
- example: Example 12 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.03 to 78
- f_number: 3.2 to 7.73
- half_field_deg: 36.69 to 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 29.03 to 78 mm at f/3.2 to 7.73, with a half field of 36.69 to 15.5
degrees. The table gives 3 positions.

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
| 1 | 29.03 | 3.2 | 36.69 | 8.6 | 10.27 | 7.741299 |
| 2 | 48 | not given | not given | 4.48 | 5.66 | 22.97793 |
| 3 | 78 | 7.73 | 15.5 | 0.6 | 3.2 | 44.60311 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -55.841 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 71.021 | 0.9 | air |  |
| 3 | 26.856 | 1 | 1.8061 / 40.9 | element 2 |
| 4 | 14.389 | 1.84 | air |  |
| 5 | 17.921 | 5 | 1.6727 / 32.1 | element 3 |
| 6 | 63.437 | d6 | air |  |
| 7 | 24.325 | 3.5 | 1.51633 / 64.1 | element 4 |
| 8 | -2890.511 | 0.3 | air |  |
| 9 | 22 | 2 | 1.492 / 57 | element 5 |
| 10 | 23 | 1 | air | asphere |
| 11 | 39.561 | 1.81 | 1.72825 / 28.5 | element 6 |
| 12 | 13.827 | 6.11 | 1.51633 / 64.1 | element 7 |
| 13 | -18.502 | d13 | air |  |
| 14 | -26 | 2 | 1.492 / 57 | element 8, asphere |
| 15 | -28 | 0.5 | air |  |
| 16 | -247.293 | 5.5 | 1.76182 / 26.6 | element 9 |
| 17 | -36.325 | 3.8 | air |  |
| 18 | -11.996 | 1.2 | 1.7725 / 49.6 | element 10 |
| 19 | -3693.295 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 2.18347 | 2.91183E-05 | 2.13663E-07 |
| 14 | 1.21531 | 6.68984E-05 | 4.38218E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.03 | mm | 0.116 | printed | Example 12 in text.md |
| f_2 | focal length | position 2 | 48 | mm | 0.192 | printed | Example 12 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_1 and A_2 are the terms of 4th and 6th order; K is the conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
