# Zoom lens, 12 elements, 1 to 12.01 mm, f/1.8 to 2.6

- lens: US5612825A/example-1
- source: US5612825A
- example: Numerical example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.01
- f_number: 1.8 to 2.6
- half_field_deg: 32.15 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with 1
aspheric surface. The focal length is 1 to 12.01 mm at f/1.8 to 2.6, with a half field of 32.15 to 3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 32.15 | 0.18 | 4.03 | 1.66 | 0.4022343 |
| 2 | 3.44 | not given | not given | 2.56 | 1.65 | 0.63 | 1.437138 |
| 3 | 12.01 | 2.6 | 3 | 3.95 | 0.26 | 1.42 | 0.6548938 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.584 | 0.255 | 1.84666 / 23.8 |  |
| 2 | 4.918 | 1.139 | 1.60311 / 60.7 |  |
| 3 | -43.318 | 0.039 | air |  |
| 4 | 4.096 | 0.599 | 1.713 / 53.8 |  |
| 5 | 10.014 | d5 | air |  |
| 6 | 6.188 | 0.117 | 1.883 / 40.8 |  |
| 7 | 1.209 | 0.52 | air |  |
| 8 | -2.22 | 0.117 | 1.7725 / 49.6 |  |
| 9 | 2.22 | 0.15 | air |  |
| 10 | 2.646 | 0.353 | 1.84666 / 23.8 |  |
| 11 | -11.64 | d11 | air |  |
| 12 | infinity | 0.216 | air | stop |
| 13 | 2.915 | 0.613 | 1.58313 / 59.4 | asphere |
| 14 | -8.355 | 0.029 | air |  |
| 15 | 2.695 | 0.458 | 1.63854 / 55.4 |  |
| 16 | -24.147 | 0.123 | air |  |
| 17 | 6.138 | 0.137 | 1.72825 / 28.5 |  |
| 18 | 1.714 | d18 | air |  |
| 19 | 2.55 | 0.117 | 1.80518 / 25.4 |  |
| 20 | 1.424 | 0.53 | 1.51633 / 64.2 |  |
| 21 | -14.796 | 0.029 | air |  |
| 22 | 5.917 | 0.235 | 1.51633 / 64.2 |  |
| 23 | -31.294 | 0.589 | air |  |
| 24 | infinity | 0.982 | 1.51633 / 64.2 | filter or cover glass |
| 25 | infinity | d25 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 1.432 | -2.274E-02 | -2.665E-03 | -2.484E-04 | 1.433E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of numerical example 1 in text.md |
| f_2 | focal length | position 2 | 3.44 | mm | 0.0138 | printed | lens table of numerical example 1 in text.md |
| f_3 | focal length | position 3 | 12.01 | mm | 0.048 | printed | lens table of numerical example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
