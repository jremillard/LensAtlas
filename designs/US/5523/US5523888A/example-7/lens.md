# Zoom lens, 14 elements, 28.84 to 101.49 mm, f/3.8 to 8.2

- lens: US5523888A/example-7
- source: US5523888A
- example: Numerical example 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 101.49
- f_number: 3.8 to 8.2
- half_field_deg: 36.9 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with 1
aspheric surface. The focal length is 28.84 to 101.49 mm at f/3.8 to 8.2, with a half field of 36.9
to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/9
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 3.8 | 36.9 | 7.17 | 2.6 | 11.94 | 6.959875 |
| 2 | 53.45 | not given | not given | 2.94 | 12.69 | 5.96 | 22.53507 |
| 3 | 101.49 | 8.2 | 12.05 | 0.49 | 23.55 | 0.8 | 48.98568 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -89.96 | 1.3 | 1.7725 / 49.6 |  |
| 2 | 31.72 | 1.19 | air |  |
| 3 | 56.05 | 1.2 | 1.713 / 53.8 |  |
| 4 | 28.28 | 0.88 | air |  |
| 5 | 27.97 | 2.6 | 1.80518 / 25.4 |  |
| 6 | 115.76 | d6 | air |  |
| 7 | 32.45 | 0.9 | 1.84666 / 23.8 |  |
| 8 | 17.7 | 2.5 | 1.48749 / 70.2 |  |
| 9 | 97.69 | 0.3 | air |  |
| 10 | 30.58 | 2.8 | 1.618 / 63.4 |  |
| 11 | -50.59 | d11 | air |  |
| 12 | -17.19 | 0.87 | 1.64769 / 33.8 |  |
| 13 | -65.18 | 1.1 | air |  |
| 14 | infinity | 0.7 | air | stop |
| 15 | -135.55 | 0.8 | 1.48749 / 70.2 |  |
| 16 | 29.17 | 2.68 | 1.84666 / 23.8 |  |
| 17 | -46.54 | 3.52 | air |  |
| 18 | 43.19 | 1.1 | 1.84666 / 23.8 |  |
| 19 | 12.16 | 5.6 | 1.58313 / 59.4 |  |
| 20 | -22.08 | d20 | air | asphere |
| 21 | -44.97 | 3.6 | 1.84666 / 23.8 |  |
| 22 | -19.71 | 0.15 | air |  |
| 23 | -22.98 | 1.3 | 1.804 / 46.6 |  |
| 24 | -243.3 | 3.51 | air |  |
| 25 | -21.35 | 1.5 | 1.788 / 47.4 |  |
| 26 | -707.09 | d26 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | -0.2834 | 1.509E-05 | -2.356E-08 | -1.656E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of numerical example 7 in text.md |
| f_2 | focal length | position 2 | 53.45 | mm | 0.214 | printed | lens table of numerical example 7 in text.md |
| f_3 | focal length | position 3 | 101.49 | mm | 0.406 | printed | lens table of numerical example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
