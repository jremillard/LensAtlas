# Zoom lens, 14 elements, 28.84 to 101.28 mm, f/3.8 to 8.2

- lens: US5523888A/example-2
- source: US5523888A
- example: Numerical example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 101.28
- f_number: 3.8 to 8.2
- half_field_deg: 36.9 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with 2
aspheric surfaces. The focal length is 28.84 to 101.28 mm at f/3.8 to 8.2, with a half field of 36.9
to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/9
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 3.8 | 36.9 | 6 | 2.6 | 10.65 | 5.222393 |
| 2 | 54.75 | not given | not given | 3.54 | 11.98 | 4.39 | 21.85366 |
| 3 | 101.28 | 8.2 | 12.05 | 0.5 | 26.3 | 0.69 | 41.50357 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.13 | 1.3 | 1.804 / 46.6 |  |
| 2 | 23.11 | 3.5 | 1.80518 / 25.4 |  |
| 3 | 314.23 | 0.45 | air |  |
| 4 | 282.2 | 1.1 | 1.59551 / 39.2 |  |
| 5 | 38.53 | d5 | air | asphere |
| 6 | 38.86 | 1 | 1.84666 / 23.8 |  |
| 7 | 19.11 | 3 | 1.48749 / 70.2 |  |
| 8 | 3090.15 | 0.3 | air |  |
| 9 | 28.26 | 3.3 | 1.618 / 63.4 |  |
| 10 | -48.98 | d10 | air |  |
| 11 | -18.17 | 0.87 | 1.64769 / 33.8 |  |
| 12 | -67.16 | 1.1 | air |  |
| 13 | infinity | 1.1 | air | stop |
| 14 | -146.59 | 0.8 | 1.48749 / 70.2 |  |
| 15 | 33.69 | 2.68 | 1.84666 / 23.8 |  |
| 16 | -46.03 | 4.65 | air |  |
| 17 | 35.62 | 1.1 | 1.84666 / 23.8 |  |
| 18 | 12.07 | 5.6 | 1.58313 / 59.4 |  |
| 19 | -25.78 | d19 | air | asphere |
| 20 | -56.4 | 4.3 | 1.84666 / 23.8 |  |
| 21 | -18.35 | 0.2 | air |  |
| 22 | -22.09 | 1.3 | 1.8061 / 41 |  |
| 23 | 437.79 | 4.94 | air |  |
| 24 | -17.68 | 1.5 | 1.7859 / 44.2 |  |
| 25 | -143.98 | d25 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0.1335 | -1.75E-08 | -3.129E-09 | -2.4E-11 |
| 19 | -0.3231 | 1.318E-05 | -3.665E-08 | -7.598E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of numerical example 2 in text.md |
| f_2 | focal length | position 2 | 54.75 | mm | 0.219 | printed | lens table of numerical example 2 in text.md |
| f_3 | focal length | position 3 | 101.28 | mm | 0.405 | printed | lens table of numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
