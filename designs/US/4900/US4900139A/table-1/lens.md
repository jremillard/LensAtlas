# Projection television lens with a thin correction lens, 6 lenses, f = 169.6 mm

- lens: US4900139A/table-1
- source: US4900139A
- example: Table I, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 169.6
- f_number: 1.2
- half_field_deg: 24.0
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens for a projection television, by U.S. Precision Lens. It throws the picture of a small,
very bright picture tube onto a large screen; a set has three of them, for red, green and blue. Most
lenses are plastic with aspheric surfaces. One strong glass lens carries most of the power, so that
warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 6 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 283.871 | 21.7 | 1.491 / 57.2 | asphere |
| 2 | -1056.263 | 49.8 | air | asphere |
| 3 | -329.768 | 7.4 | 1.673 / 32.17 |  |
| 4 | 137.72 | 0.74 | air |  |
| 5 | 142.596 | 30 | 1.589 / 61.25 |  |
| 6 | -277.752 | 0.25 | air |  |
| 7 | 133.119 | 32.4 | 1.517 / 64.17 |  |
| 8 | -253.947 | 62.1 | air |  |
| 9 | -1569.033 | 10 | 1.491 / 57.2 | asphere |
| 10 | 3665.023 | 36.42 | air | asphere |
| 11 | -69.434 | 8 | 1.517 / 64.17 |  |
| 12 | -70.013 | 18 | 1.41 / 55 |  |
| 13 | infinity | -4.337437 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.31E-07 | -3.115E-11 | 1.117E-15 | -4.454E-19 | 7.641E-23 | -3.878E-27 |
| 2 | 0 | -1.901E-07 | -2.372E-11 | 1.94E-15 | -3.978E-19 | 6.081E-23 | -3.494E-27 |
| 9 | 0 | -2.135E-08 | -3.129E-11 | -1.604E-14 | 2.514E-19 | 2.123E-21 | -2.994E-25 |
| 10 | 0 | 1.728E-07 | -6.89E-11 | 1.558E-15 | 1.647E-18 | 1.056E-21 | -1.015E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 169.6 | mm | 0.678 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The exponent of the r^12 term of surface 2 is cut off in the text (0.6081e-). It is taken as -22,
  like the size of the neighboring terms.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 169.8 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
