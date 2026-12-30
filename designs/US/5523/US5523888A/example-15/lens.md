# Zoom lens, 11 elements, 28.44 to 101.5 mm, f/3.12 to 8.8

- lens: US5523888A/example-15
- source: US5523888A
- example: Numerical example 15, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.44 to 101.5
- f_number: 3.12 to 8.8
- half_field_deg: 37.25 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements with 3
aspheric surfaces. The focal length is 28.44 to 101.5 mm at f/3.12 to 8.8, with a half field of
37.25 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/9
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 28.44 | 3.12 | 37.25 | 8.42 | 0.5 | 9.83 | 5.878483 |
| 2 | 53.72 | not given | not given | 5.55 | 4.58 | 3.75 | 24.50834 |
| 3 | 101.5 | 8.8 | 12.05 | 1.73 | 6.87 | 0.37 | 57.17765 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 390.93 | 3.6 | 1.51633 / 64.2 |  |
| 2 | -27.82 | 1.2 | 1.804 / 46.6 |  |
| 3 | 17.07 | 1.26 | air | asphere |
| 4 | 19.22 | 3.1 | 1.84665 / 23.8 |  |
| 5 | 159.84 | d5 | air |  |
| 6 | 16.75 | 1 | 1.84665 / 23.8 |  |
| 7 | 11.9 | 5 | 1.48749 / 70.2 |  |
| 8 | -20.05 | 1 | 1.84665 / 23.8 |  |
| 9 | -27.05 | d9 | air |  |
| 10 | infinity | 2.85 | air | stop |
| 11 | -25.72 | 2.66 | 1.80518 / 25.4 | asphere |
| 12 | -386.36 | 0.42 | air |  |
| 13 | -145.42 | 6.35 | 1.77249 / 49.6 |  |
| 14 | -13.98 | d14 | air | asphere |
| 15 | -46.54 | 2.7 | 1.84665 / 23.8 |  |
| 16 | -21.09 | 0.71 | air |  |
| 17 | -21.72 | 1.3 | 1.69679 / 55.5 |  |
| 18 | 317.14 | 5.37 | air |  |
| 19 | -16.72 | 1.5 | 1.77249 / 49.6 |  |
| 20 | -122.43 | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.2761 | -9.179E-06 | 1.352E-08 | -4.895E-10 |
| 11 | 5.796 | -7.867E-05 | -3.755E-07 | -1.085E-08 |
| 14 | -2.66 | -1.296E-04 | 1.492E-07 | -2.596E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.44 | mm | 0.114 | printed | lens table of numerical example 15 in text.md |
| f_2 | focal length | position 2 | 53.72 | mm | 0.3 | printed | lens table of numerical example 15 in text.md |
| f_3 | focal length | position 3 | 101.5 | mm | 0.7 | printed | lens table of numerical example 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the first radius is printed as -390.93. With +390.93 (example 9 has +163.89)
  the focal lengths follow within 0.3 to 0.6 %; as printed they are 7 to 50 % too long. A smaller
  misprint may be left.
- Misprint corrected: the conic constant of surface 3 is printed as 2.761. With 0.2761, as in
  example 9 (0.279), the light comes together at the long end; as printed no light gets through.
- The table was read by an AI from the text of the patent and traced before it was taken.
