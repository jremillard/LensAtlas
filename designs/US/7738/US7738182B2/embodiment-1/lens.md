# Wide-angle lens, 11 elements, 27.14 mm, f/1.85, diffractive

- lens: US7738182B2/embodiment-1
- source: US7738182B2
- example: First Numerical Embodiment, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.14
- f_number: 1.85
- half_field_deg: 38.55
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.348 | 2.3 | 1.69895 / 30.13 | element 1 |
| 2 | 26.877 | 7.7 | air |  |
| 3 | 287.341 | 4 | 1.80610 / 40.92 | element 2 |
| 4 | -81.547 | 5.4 | air |  |
| 5 | 161.573 | 1.4 | 1.43875 / 94.99 | element 3 |
| 6 | 16.31 | 7 | air |  |
| 7 | -22.754 | 1.2 | 1.49700 / 81.54 | element 4 |
| 8 | -57.407 | 0.2 | air |  |
| 9 | 30.096 | 7.12 | 1.80610 / 40.92 | element 5 |
| 10 | -54.258 | 3.2 | air |  |
| 11 | infinity | 3.8 | air | stop |
| 12 | -38.6 | 1.8 | 1.58267 / 46.40 | element 6 |
| 13 | -45.345 | 3.12 | air | asphere |
| 14 | -229.998 | 6.29 | 1.62280 / 57.05 | element 7 |
| 15 | -17.557 | 2.33 | 1.80518 / 25.42 | element 8 |
| 16 | -480.929 | 1.1 | air |  |
| 17 | -68.236 | 3.3 | 1.77250 / 49.60 | element 9, asphere |
| 18 | -23.979 | 0.2 | air |  |
| 19 | -44.37 | 2 | 1.77250 / 49.60 | element 10 |
| 20 | -50 | 3 | 1.77250 / 49.60 | diffractive, element 11 |
| 21 | -29.31 | 38.06978 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -5.551948 | 1.822028E-05 | -1.163476E-08 | 1.892872E-10 |
| 17 | -2.43706 | -4.919794E-06 | -6.089238E-08 | 1.709518E-10 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 20 | -2.85E-04 | 3.25532E-06 | -2.902145E-08 | 7.861186E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.14 | mm | 0.109 | printed | lens table of First Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Paraxial check: the printed focal length follows only with the power of the diffractive face, so
  its terms count as in the Conventions.
- The table was read by an AI from the text of the patent and traced before it was taken.
