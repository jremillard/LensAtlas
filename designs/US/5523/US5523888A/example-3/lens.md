# Zoom lens, 14 elements, 28.84 to 101.54 mm, f/3.5 to 8.2

- lens: US5523888A/example-3
- source: US5523888A
- example: Numerical example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 101.54
- f_number: 3.5 to 8.2
- half_field_deg: 36.9 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with 1
aspheric surface. The focal length is 28.84 to 101.54 mm at f/3.5 to 8.2, with a half field of 36.9
to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/9
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 3.5 | 36.9 | 7.06 | 1.8 | 11.69 | 5.176 |
| 2 | 53.17 | not given | not given | 4.32 | 9.05 | 5.15 | 22.85682 |
| 3 | 101.54 | 8.2 | 12.05 | 0.94 | 21.34 | 0.66 | 48.04161 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -92.99 | 1.3 | 1.7725 / 49.6 |  |
| 2 | 35 | 1.99 | air |  |
| 3 | 43.43 | 1.2 | 1.713 / 53.8 |  |
| 4 | 25.1 | 2.6 | 1.80518 / 25.4 |  |
| 5 | 67.27 | d5 | air |  |
| 6 | 33.52 | 0.9 | 1.84666 / 23.8 |  |
| 7 | 17.95 | 2.5 | 1.48749 / 70.2 |  |
| 8 | 89.93 | 0.3 | air |  |
| 9 | 30.32 | 2.8 | 1.618 / 63.4 |  |
| 10 | -52.44 | d10 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | -17.76 | 0.85 | 1.64769 / 33.8 |  |
| 13 | -64.57 | 0.88 | air |  |
| 14 | -106.1 | 0.8 | 1.48749 / 70.2 |  |
| 15 | 35.88 | 2.68 | 1.84666 / 23.8 |  |
| 16 | -45.76 | 4.77 | air |  |
| 17 | 40.58 | 1.1 | 1.84666 / 23.8 |  |
| 18 | 13.46 | 5.6 | 1.58313 / 59.4 |  |
| 19 | -22.39 | d19 | air | asphere |
| 20 | -45.76 | 3.6 | 1.84666 / 23.8 |  |
| 21 | -18.79 | 0.15 | air |  |
| 22 | -23.35 | 1.3 | 1.8061 / 41 |  |
| 23 | -512.49 | 5.03 | air |  |
| 24 | -16.73 | 1.5 | 1.7859 / 44.2 |  |
| 25 | -86.24 | d25 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.2924 | 1.535E-05 | -6.564E-09 | -5.435E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of numerical example 3 in text.md |
| f_2 | focal length | position 2 | 53.17 | mm | 0.213 | printed | lens table of numerical example 3 in text.md |
| f_3 | focal length | position 3 | 101.54 | mm | 0.406 | printed | lens table of numerical example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
