# Zoom lens, 13 elements, 28.84 to 83.43 mm, f/3.9 to 7.4

- lens: US5523888A/example-8
- source: US5523888A
- example: Numerical example 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 83.43
- f_number: 3.9 to 7.4
- half_field_deg: 36.9 to 14.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with 2
aspheric surfaces. The focal length is 28.84 to 83.43 mm at f/3.9 to 7.4, with a half field of 36.9
to 14.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/8
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 3.9 | 36.9 | 6.25 | 2 | 13.44 | 8.096884 |
| 2 | 49.42 | not given | not given | 4.19 | 11.1 | 5.82 | 24.3441 |
| 3 | 83.43 | 7.4 | 14.5 | 1.05 | 22.35 | 0.89 | 42.88359 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -90.17 | 1.3 | 1.7725 / 49.6 |  |
| 2 | 32.23 | 2.51 | air |  |
| 3 | 51.37 | 1.2 | 1.713 / 53.8 |  |
| 4 | 25.57 | 2.8 | 1.80518 / 25.4 |  |
| 5 | 83.16 | d5 | air |  |
| 6 | 32.7 | 0.9 | 1.84666 / 23.8 |  |
| 7 | 17.75 | 2.8 | 1.48749 / 70.2 |  |
| 8 | 98.57 | 0.3 | air |  |
| 9 | 30.46 | 3 | 1.618 / 63.4 |  |
| 10 | -45.64 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | -17.6 | 0.85 | 1.64769 / 33.8 |  |
| 13 | -63.35 | 1.92 | air |  |
| 14 | -107.89 | 0.8 | 1.48749 / 70.2 |  |
| 15 | 35.6 | 2.68 | 1.84666 / 23.8 |  |
| 16 | -46.75 | 3.85 | air |  |
| 17 | 46.78 | 1.1 | 1.84666 / 23.8 |  |
| 18 | 14.03 | 5.6 | 1.58313 / 59.4 |  |
| 19 | -23.66 | d19 | air | asphere |
| 20 | -29.25 | 3.6 | 1.84666 / 23.8 |  |
| 21 | -17.86 | 2.81 | air |  |
| 22 | -14.82 | 1.3 | 1.8061 / 41 | asphere |
| 23 | 183.33 | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.3678 | 1.757E-05 | 1.288E-08 | -6.733E-10 |
| 22 | 0.04715 | 1.556E-05 | 5.971E-08 | 5.147E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of numerical example 8 in text.md |
| f_2 | focal length | position 2 | 49.42 | mm | 0.198 | printed | lens table of numerical example 8 in text.md |
| f_3 | focal length | position 3 | 83.43 | mm | 0.334 | printed | lens table of numerical example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
