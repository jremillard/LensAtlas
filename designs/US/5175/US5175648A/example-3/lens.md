# Zoom lens, 9 elements, 29.11 to 78.25 mm, f/3.28 to 7.49

- lens: US5175648A/example-3
- source: US5175648A
- example: Example 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.11 to 78.25
- f_number: 3.28 to 7.49
- half_field_deg: 36.61 to 15.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 29.11 to 78.25 mm at f/3.28 to 7.49, with a half field of 36.61 to
15.45 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 29.11 | 3.28 | 36.61 | 13.43 | 8.56 | 10.76 |
| 2 | 47.982 | not given | not given | 6.42 | 5.24 | 25.01 |
| 3 | 78.25 | 7.49 | 15.45 | 0.6 | 3.5 | 45.05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -41.868 | 1.3 | 1.8061 / 40.9 | element 1 |
| 2 | 18.403 | 1.31 | air |  |
| 3 | 21.8 | 4.8 | 1.71736 / 29.5 | element 2 |
| 4 | -122.85 | d4 | air |  |
| 5 | 18.262 | 2.5 | 1.65844 / 50.9 | element 3 |
| 6 | 45.978 | 1.32 | air |  |
| 7 | 38.608 | 1.2 | 1.492 / 57 | element 4 |
| 8 | 817.758 | 0.5 | air | asphere |
| 9 | 100.341 | 1 | 1.72825 / 28.5 | element 5 |
| 10 | 14.183 | 6 | 1.48749 / 70.2 | element 6 |
| 11 | -18.002 | d11 | air |  |
| 12 | -85.035 | 1.2 | 1.492 / 57 | element 7, asphere |
| 13 | -244.964 | 2.64 | air |  |
| 14 | -491.355 | 4 | 1.76182 / 26.6 | element 8 |
| 15 | -27.053 | 2.92 | air |  |
| 16 | -12.273 | 1.2 | 1.7725 / 49.6 | element 9 |
| 17 | 106.435 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -0.973573 | 7.39608E-05 | 2.07611E-07 |
| 12 | 1.3831 | 4.79295E-05 | 3.54289E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.11 | mm | 0.116 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.76 | mm | 0.07 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.01 | mm | 0.07 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 78.25 | mm | 0.313 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 45.05 | mm | 0.07 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_1 and A_2 are the terms of 4th and 6th order; K is the conic constant.
- The middle focal length is printed as 47.00; the spaces of that line give 47.98 mm and the printed
  image distance 25.01 agrees. All other examples have 48.0 in the middle, so 47.98 is meant. It is
  not used as an expected value.
- The table was read by an AI from the text of the patent and traced before it was taken.
