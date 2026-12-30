# Zoom lens, 14 elements, 28.84 to 101.49 mm, f/3.8 to 8.2

- lens: US5523888A/example-1
- source: US5523888A
- example: Numerical example 1, in text.md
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
| 1 | 28.84 | 3.8 | 36.9 | 7.01 | 2.6 | 11.91 | 6.999789 |
| 2 | 53.64 | not given | not given | 2.78 | 12.83 | 5.81 | 22.64976 |
| 3 | 101.49 | 8.2 | 12.05 | 0.2 | 23.25 | 0.75 | 49.11244 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -97.4 | 1.3 | 1.7725 / 49.6 |  |
| 2 | 31.81 | 1.16 | air |  |
| 3 | 55.44 | 1.2 | 1.713 / 53.8 |  |
| 4 | 28.39 | 0.88 | air |  |
| 5 | 28 | 2.6 | 1.80518 / 25.4 |  |
| 6 | 109.66 | d6 | air |  |
| 7 | 32.52 | 0.9 | 1.84666 / 23.8 |  |
| 8 | 17.67 | 2.5 | 1.48749 / 70.2 |  |
| 9 | 95.9 | 0.3 | air |  |
| 10 | 30.71 | 2.8 | 1.618 / 63.4 |  |
| 11 | -50.14 | d11 | air |  |
| 12 | -17.18 | 0.87 | 1.64769 / 33.8 |  |
| 13 | -66.48 | 1.1 | air |  |
| 14 | infinity | 1.1 | air | stop |
| 15 | -121.4 | 0.8 | 1.48749 / 70.2 |  |
| 16 | 28.56 | 2.68 | 1.84666 / 23.8 |  |
| 17 | -46.26 | 3.2 | air |  |
| 18 | 43.2 | 1.1 | 1.84666 / 23.8 |  |
| 19 | 12.23 | 5.6 | 1.58313 / 59.4 |  |
| 20 | -22.17 | d20 | air | asphere |
| 21 | -48.29 | 3.6 | 1.84666 / 23.8 |  |
| 22 | -19.52 | 0.15 | air |  |
| 23 | -22.6 | 1.3 | 1.8061 / 41 |  |
| 24 | -218.09 | 3.56 | air |  |
| 25 | -20.01 | 1.5 | 1.7859 / 44.2 |  |
| 26 | -415.6 | d26 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | -0.2876 | 1.41E-05 | -3.293E-08 | -1.524E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of numerical example 1 in text.md |
| f_2 | focal length | position 2 | 53.64 | mm | 0.215 | printed | lens table of numerical example 1 in text.md |
| f_3 | focal length | position 3 | 101.49 | mm | 0.406 | printed | lens table of numerical example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the thickness `D10` is printed as 5.80. With 2.80, as in example 3 and close
  to the 3.0 to 3.3 of the others, the focal lengths follow within 0.1 %; as printed they are up to
  0.5 % too long.
- The table was read by an AI from the text of the patent and traced before it was taken.
