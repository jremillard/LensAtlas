# Wide-angle lens, 11 elements, 25 mm, f/1.45, diffractive

- lens: US7738182B2/embodiment-3
- source: US7738182B2
- example: Third Numerical Embodiment, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 1.45
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for cameras by Canon from the patent "Image pickup optical system and image pickup
apparatus including the same". It has 11 elements. A diffractive face corrects the color errors.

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
- Half field: 40.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.121 | 2.5 | 1.74950 / 35.30 | element 1 |
| 2 | 32.095 | 6.83 | air |  |
| 3 | 65.703 | 2 | 1.71300 / 53.87 | element 2 |
| 4 | 43.793 | 4.48 | air |  |
| 5 | 131.902 | 4.68 | 1.72825 / 28.46 | element 3 |
| 6 | -163.186 | 4.35 | air |  |
| 7 | 42.146 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 59.274 | 1.57 | 1.49700 / 81.54 | element 5 |
| 9 | 20.134 | 8.3 | air |  |
| 10 | infinity | 7.16 | air | flare stop |
| 11 | 35.173 | 6.16 | 1.80400 / 46.57 | element 6, asphere |
| 12 | -85.566 | 0.14 | air |  |
| 13 | 416.81 | 2 | 1.71736 / 29.50 | element 7 |
| 14 | 61.735 | 4.82 | air |  |
| 15 | infinity | 6.97 | air | stop |
| 16 | -17.979 | 2.8 | 1.78800 / 47.37 | element 8, asphere |
| 17 | -15.435 | 4.03 | 1.84666 / 23.78 | diffractive, element 9 |
| 18 | -44.511 | 1.35 | air | asphere |
| 19 | -65.915 | 5.5 | 1.60300 / 65.44 | element 10 |
| 20 | -25.408 | 0.5 | air |  |
| 21 | -143.21 | 5.87 | 1.77250 / 49.60 | element 11 |
| 22 | -28.172 | 38.37243 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.02923215 | 6.397828E-06 | 1.291866E-08 | 1.776586E-11 |
| 16 | 0.1831745 | -1.465469E-05 | -4.39642E-08 | -3.895783E-10 |
| 18 | 0.1866496 | 1.340848E-05 | 1.362589E-08 | -1.731705E-11 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 17 | -4.5E-04 | -4.160004E-07 | -6.436551E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | lens table of Third Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Paraxial check: the printed focal length follows only with the power of the diffractive face, so
  its terms count as in the Conventions.
- The table was read by an AI from the text of the patent and traced before it was taken.
