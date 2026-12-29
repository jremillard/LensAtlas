# Projection television lens with four lenses, f/1.0, f = 78.18 mm

- lens: US4755028A/table-1
- source: US4755028A
- example: Table I, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.18
- f_number: 1.0
- half_field_deg: 33.24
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
- Stop: 30.23 behind surface after, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -671.234 | 8 | 1.492 / 57.1 | asphere |
| 2 | -207.481 | 32.506 | air | asphere |
| 3 | 73.416 | 20 | 1.526 / 60 |  |
| 4 | -205.356 | 10.32 | air |  |
| 5 | 497.492 | 9 | 1.492 / 57.1 | asphere |
| 6 | -184.865 | 48.788 | air | asphere |
| 7 | -39.698 | 3.5 | 1.586 / 34 | asphere |
| 8 | -42 | 7 | 1.432 / 50 |  |
| 9 | infinity | -5.285068 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | -2.15E-06 | 2.969E-10 | 4.509E-13 | -2.485E-16 | 1.182E-19 | -2.974E-23 |
| 2 | 0 | -1.471E-06 | 6.231E-10 | 3.104E-14 | 1.427E-16 | -7.749E-20 | 1.15E-23 |
| 5 | 0 | 1.369E-06 | 4.434E-10 | 4.55E-13 | 8.954E-17 | -1.127E-19 | 5.257E-23 |
| 6 | -1 | 1.816E-06 | 9.665E-10 | 6.075E-14 | 2.914E-16 | 1.631E-20 | 1.263E-23 |
| 7 | 0.01 | -7.748E-06 | 1.315E-08 | -1.146E-11 | 6.217E-15 | -2.791E-18 | 8.71E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.18 | mm | 0.47 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant -1 stands in the table under the surfaces 1, 2 and 5 without a visible column.
  It is taken for surface 1. For the light on the axis it makes hardly a difference.
- Between the last lens and the tube is a cooling liquid with an index of about 1.41.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 78.05 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
