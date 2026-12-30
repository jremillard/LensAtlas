# Telephoto lens, 13 elements, 86.48 mm, f/1.24

- lens: US12405462B2/example-3
- source: US12405462B2
- example: Example 3, in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86.48
- f_number: 1.24
- half_field_deg: 14.04
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon from a patent on optical systems. It has 13 elements and one aspheric
surface. The focal length is 86.48 mm at f/1.24, with a half field of 14.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.414 | 16.1 | 1.497 / 81.5 | element 1 |
| 2 | -288.715 | 3 | 1.75 / 38.7 | element 2 |
| 3 | 173.526 | 19.23 | air |  |
| 4 | 77.582 | 4.33 | 2.00272 / 19.3 | element 3 |
| 5 | 119.471 | 0.3 | air |  |
| 6 | 39.887 | 11.14 | 1.497 / 81.5 | element 4 |
| 7 | 235.878 | 8.68 | air |  |
| 8 | 82.93 | 2.5 | 1.85478 / 24.8 | element 5, asphere |
| 9 | 29.624 | 8.89 | air |  |
| 10 | infinity | 2.87 | air |  |
| 11 | -94.457 | 1.5 | 1.85478 / 24.8 | element 6 |
| 12 | 35.879 | 7.88 | 1.883 / 40.8 | element 7 |
| 13 | -75.577 | 1.42 | air |  |
| 14 | -45.597 | 1.7 | 1.54072 / 47.2 | element 8 |
| 15 | 69.967 | 6.19 | 1.95375 / 32.3 | element 9 |
| 16 | -61.056 | 2.01 | air |  |
| 17 | 140.248 | 6.87 | 1.95375 / 32.3 | element 10 |
| 18 | -51.742 | 2.2 | 1.673 / 38.1 | element 11 |
| 19 | 55.509 | 6.38 | air |  |
| 20 | -47.003 | 1.65 | 1.6727 / 32.1 | element 12 |
| 21 | -1008.76 | 0.2 | air |  |
| 22 | 77.245 | 4.77 | 1.90043 / 37.4 | element 13 |
| 23 | 1395.353 | 12.35 | air |  |
| 24 | infinity | 2 | 1.51633 / 64.1 | filter |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -3.41965E-06 | -7.44591E-10 | 1.00265E-12 | -3.5755E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.48 | mm | 0.346 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
