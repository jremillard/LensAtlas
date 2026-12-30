# Zoom lens, 14 elements, 30.9 to 107.02 mm, f/3.5 to 9

- lens: US5523888A/example-6
- source: US5523888A
- example: Numerical example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.9 to 107.02
- f_number: 3.5 to 9
- half_field_deg: 35 to 11.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with 1
aspheric surface. The focal length is 30.9 to 107.02 mm at f/3.5 to 9, with a half field of 35 to
11.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/9
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.9 | 3.5 | 35 | 5.7 | 0.8 | 2.8 | 9.73 | 6.481959 |
| 2 | 57.06 | not given | not given | 3.69 | 3.95 | 8.15 | 4.09 | 24.01707 |
| 3 | 107.02 | 9 | 11.45 | 0.81 | 11.99 | 7.07 | 0.79 | 53.14664 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.65 | 1.3 | 1.7725 / 49.6 |  |
| 2 | 50.97 | 2.03 | air |  |
| 3 | 35.27 | 3.5 | 1.80518 / 25.4 |  |
| 4 | -4607.45 | 0.5 | air |  |
| 5 | -327.52 | 1.2 | 1.65844 / 50.9 |  |
| 6 | 40.32 | d6 | air |  |
| 7 | 33.94 | 1 | 1.84666 / 23.8 |  |
| 8 | 17.3 | 2.9 | 1.48749 / 70.2 |  |
| 9 | 128.62 | 0.3 | air |  |
| 10 | 29.59 | 2.8 | 1.60311 / 60.7 |  |
| 11 | -48.87 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -16.66 | 0.85 | 1.64769 / 33.8 |  |
| 14 | -69.94 | 1.17 | air |  |
| 15 | -310.27 | 0.8 | 1.48749 / 70.2 |  |
| 16 | 38.9 | 2.68 | 1.84666 / 23.8 |  |
| 17 | -43.33 | 4.51 | air |  |
| 18 | 38.7 | 1.1 | 1.84666 / 23.8 |  |
| 19 | 13.51 | 5.6 | 1.58313 / 59.4 |  |
| 20 | -21.49 | d20 | air | asphere |
| 21 | -75 | 3.7 | 1.84666 / 23.8 |  |
| 22 | -19.1 | 0.2 | air |  |
| 23 | -20.77 | 1.3 | 1.8061 / 41 |  |
| 24 | 63.09 | 5.32 | air |  |
| 25 | -17.24 | 1.5 | 1.7859 / 44.2 |  |
| 26 | -50 | d26 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | -0.2878 | 2.06E-05 | 1.344E-08 | -7.158E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9 | mm | 0.124 | printed | lens table of numerical example 6 in text.md |
| f_2 | focal length | position 2 | 57.06 | mm | 0.228 | printed | lens table of numerical example 6 in text.md |
| f_3 | focal length | position 3 | 107.02 | mm | 0.428 | printed | lens table of numerical example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
