# Zoom lens, 14 elements, 28.84 to 101.5 mm, f/3.5 to 8.2

- lens: US5523888A/example-4
- source: US5523888A
- example: Numerical example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 101.5
- f_number: 3.5 to 8.2
- half_field_deg: 36.9 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with 1
aspheric surface. The focal length is 28.84 to 101.5 mm at f/3.5 to 8.2, with a half field of 36.9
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
| 1 | 28.84 | 3.5 | 36.9 | 7.08 | 2.6 | 10.1 | 4.884194 |
| 2 | 53.85 | not given | not given | 4.54 | 12.19 | 4.32 | 21.21914 |
| 3 | 101.5 | 8.2 | 12.05 | 1.45 | 21.64 | 0.82 | 46.80183 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -88.02 | 1.3 | 1.7725 / 49.6 |  |
| 2 | 46.12 | 1.04 | air |  |
| 3 | 45.13 | 2.9 | 1.80518 / 25.4 |  |
| 4 | -149.73 | 1.2 | 1.65844 / 50.9 |  |
| 5 | 38.02 | d5 | air |  |
| 6 | 37.38 | 1 | 1.84666 / 23.8 |  |
| 7 | 18.65 | 2.9 | 1.48749 / 70.2 |  |
| 8 | 157.55 | 0.3 | air |  |
| 9 | 27.35 | 3.1 | 1.60311 / 60.7 |  |
| 10 | -51.26 | d10 | air |  |
| 11 | -17.43 | 0.87 | 1.64769 / 33.8 |  |
| 12 | -64.45 | 1.1 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -291.09 | 0.8 | 1.48749 / 70.2 |  |
| 15 | 37.16 | 2.68 | 1.84666 / 23.8 |  |
| 16 | -43.91 | 4.45 | air |  |
| 17 | 38.1 | 1.1 | 1.84666 / 23.8 |  |
| 18 | 12.77 | 5.6 | 1.58313 / 59.4 |  |
| 19 | -23.29 | d19 | air | asphere |
| 20 | -54.35 | 4 | 1.84666 / 23.8 |  |
| 21 | -18.59 | 0.2 | air |  |
| 22 | -21.49 | 1.3 | 1.8061 / 41 |  |
| 23 | 82.65 | 5.75 | air |  |
| 24 | -16.5 | 1.5 | 1.7859 / 44.2 |  |
| 25 | -44.14 | d25 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.2757 | 1.867E-05 | -1.44E-08 | -3.877E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of numerical example 4 in text.md |
| f_2 | focal length | position 2 | 53.85 | mm | 0.215 | printed | lens table of numerical example 4 in text.md |
| f_3 | focal length | position 3 | 101.5 | mm | 0.406 | printed | lens table of numerical example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
