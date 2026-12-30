# Wide-angle lens, 15 elements, 23.5 mm, f/1.46

- lens: US12674961B2/example-3
- source: US12674961B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.5
- f_number: 1.46
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon from a patent on optical systems. It has 15 elements and 2 aspheric
surfaces. The focal length is 23.5 mm at f/1.46, with a half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.765 | 1.4 | 1.487 / 70.23 | element 1 |
| 2 | 23 | 4.899 | air |  |
| 3 | 43.564 | 1.2 | 1.497 / 81.54 | element 2 |
| 4 | 23.747 | 17.694 | air |  |
| 5 | -23.433 | 1.296 | 1.497 / 81.54 | element 3 |
| 6 | -74.68 | 0.149 | air |  |
| 7 | 190.78 | 8.982 | 1.72 / 50.23 | element 4 |
| 8 | -20 | 1.3 | 1.855 / 24.8 | element 5 |
| 9 | -45.59 | 0.307 | air |  |
| 10 | infinity | 0.2 | air |  |
| 11 | 308.809 | 4.67 | 2.001 / 29.13 | element 6 |
| 12 | -56.776 | 2.967 | air |  |
| 13 | 34.354 | 3.217 | 1.595 / 67.74 | element 7 |
| 14 | 61.105 | 3.198 | air |  |
| 15 | infinity | 0.5 | air |  |
| 16 | 37.765 | 1.3 | 1.613 / 44.27 | element 8 |
| 17 | 23.405 | 12.534 | air |  |
| 18 | -30.562 | 4.711 | 1.439 / 94.66 | element 9 |
| 19 | -15.938 | 1.1 | 1.77 / 29.74 | element 10 |
| 20 | -65.923 | 0 | air |  |
| 21 | infinity | 0.199 | air |  |
| 22 | 55.261 | 9.114 | 1.439 / 94.66 | element 11 |
| 23 | -27.499 | 0.348 | air |  |
| 24 | 173.13 | 5.671 | 1.804 / 46.58 | element 12, asphere |
| 25 | -51.85 | 2.449 | air | asphere |
| 26 | 97.004 | 6.924 | 2.001 / 29.13 | element 13 |
| 27 | -44.738 | 1.15 | 1.77 / 29.74 | element 14 |
| 28 | 44.517 | 6.169 | air |  |
| 29 | -46.599 | 1.3 | 1.77 / 29.74 | element 15 |
| 30 | -81.144 | 12.487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 24 | 0 | -5.806869E-06 | 1.438125E-09 | 3.668843E-11 | -8.190791E-14 | -1.818806E-17 |
| 25 | 0 | 4.107567E-06 | 1.739424E-09 | 4.037293E-11 | -5.003848E-14 | -5.128412E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.5 | mm | 0.094 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 12.487 | mm | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
