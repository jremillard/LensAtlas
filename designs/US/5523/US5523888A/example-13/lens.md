# Zoom lens, 11 elements, 29.09 to 101.23 mm, f/4.6 to 9.4

- lens: US5523888A/example-13
- source: US5523888A
- example: Numerical example 13, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.09 to 101.23
- f_number: 4.6 to 9.4
- half_field_deg: 36.65 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements with 3
aspheric surfaces. The focal length is 29.09 to 101.23 mm at f/4.6 to 9.4, with a half field of
36.65 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/10 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 29.09 | 4.6 | 36.65 | 11.14 | 1.02 | 8.84 | 7.988402 |
| 2 | 54.27 | not given | not given | 8.17 | 4.32 | 3.07 | 27.47326 |
| 3 | 101.23 | 9.4 | 12.05 | 0.66 | 7.18 | 0.59 | 55.49359 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -710.58 | 2.2 | 1.5927 / 35.3 |  |
| 2 | -49.11 | 0.7 | air |  |
| 3 | -33.11 | 1.2 | 1.8348 / 42.7 |  |
| 4 | 29.53 | 0.28 | air |  |
| 5 | 30.8 | 2.5 | 1.84665 / 23.8 |  |
| 6 | 606.2 | d6 | air |  |
| 7 | 19.06 | 0.9 | 1.84665 / 23.8 |  |
| 8 | 13.2 | 3.8 | 1.48749 / 70.2 |  |
| 9 | -30.69 | d9 | air |  |
| 10 | infinity | 3.33 | air | stop |
| 11 | -24.42 | 1.31 | 1.80518 / 25.4 | asphere |
| 12 | -79.74 | 0.45 | air |  |
| 13 | -42.23 | 6.91 | 1.69679 / 55.5 |  |
| 14 | -12.5 | 0.5 | air |  |
| 15 | -19.63 | 2 | 1.49171 / 57.4 | asphere |
| 16 | -16.68 | d16 | air | asphere |
| 17 | -34.37 | 2.7 | 1.80518 / 25.4 |  |
| 18 | -19.08 | 1.06 | air |  |
| 19 | -29.41 | 1.3 | 1.77249 / 49.6 |  |
| 20 | -99.21 | 4 | air |  |
| 21 | -15.95 | 1.5 | 1.77249 / 49.6 |  |
| 22 | 158.2 | d22 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 4.913 | -1.096E-04 | -8.682E-07 | -5.993E-09 |
| 15 | 1.189 | 2.496E-05 | 1.855E-07 | 1.056E-09 |
| 16 | -4.044e-05 | 1.201E-06 | 3.462E-10 | 7.001E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.09 | mm | 0.116 | printed | lens table of numerical example 13 in text.md |
| f_2 | focal length | position 2 | 54.27 | mm | 0.217 | printed | lens table of numerical example 13 in text.md |
| f_3 | focal length | position 3 | 101.23 | mm | 0.51 | printed | lens table of numerical example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table does not mark the stop. The text puts it between the second and the third lens unit,
  where the plane surface 10 stands; examples 10 and 15 mark the same surface. With it the picture
  is sharp from edge to edge.
- Misprint corrected: the first set of aspheric terms is printed for R1. It belongs to surface 11
  (example 10 has nearly the same terms there): only then does the light come together.
- The focal length at position 3 is 0.5 % longer than printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
