# Wide-angle lens, 12 elements, 24.5 mm, f/1.45, diffractive

- lens: US7738182B2/embodiment-2
- source: US7738182B2
- example: Second Numerical Embodiment, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.5
- f_number: 1.45
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for cameras by Canon from the patent "Image pickup optical system and image pickup
apparatus including the same". It has 12 elements. A diffractive face corrects the color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.929 | 2.5 | 1.74950 / 35.30 | element 1 |
| 2 | 31.485 | 6.83 | air |  |
| 3 | 69.545 | 2 | 1.71300 / 53.87 | element 2 |
| 4 | 46.04 | 4.48 | air |  |
| 5 | 156.773 | 4.68 | 1.72825 / 28.46 | element 3 |
| 6 | -141.762 | 4.35 | air |  |
| 7 | 45.754 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 64.194 | 1.57 | 1.49700 / 81.54 | element 5 |
| 9 | 20.762 | 8.3 | air |  |
| 10 | infinity | 7.16 | air | flare stop |
| 11 | 33.603 | 6.16 | 1.80400 / 46.57 | element 6, asphere |
| 12 | -81.948 | 0.14 | air |  |
| 13 | 532.934 | 2 | 1.71736 / 29.50 | element 7 |
| 14 | 57.86 | 4.82 | air |  |
| 15 | infinity | 6.97 | air | stop |
| 16 | -18.245 | 2.8 | 1.78800 / 47.37 | element 8, asphere |
| 17 | -15 | 4.03 | 1.84666 / 23.78 | element 9 |
| 18 | -45 | 1.35 | air | asphere |
| 19 | -61.98 | 5.5 | 1.60300 / 65.44 | element 10 |
| 20 | -25.495 | 0.5 | air |  |
| 21 | -198.359 | 2.04 | 1.77250 / 49.60 | element 11 |
| 22 | -70 | 3.83 | 1.77250 / 49.60 | diffractive, element 12 |
| 23 | -28.95 | 38.00155 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | 0 | 4.819838E-06 | 1.457874E-08 |
| 16 | 0 | -1.47147E-05 | -8.790018E-08 |
| 18 | 0 | 1.340848E-05 | 1.117091E-08 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 22 | -2.5E-04 | 1.401522E-07 | -3.426628E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.5 | mm | 0.098 | printed | lens table of Second Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Paraxial check: the printed focal length follows only with the power of the diffractive face, so
  its terms count as in the Conventions.
- The table was read by an AI from the text of the patent and traced before it was taken.
