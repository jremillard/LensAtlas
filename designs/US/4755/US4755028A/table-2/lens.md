# Projection television lens with four lenses, f/1.0, f = 78.03 mm

- lens: US4755028A/table-2
- source: US4755028A
- example: Table II, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.03
- f_number: 1.0
- half_field_deg: 33.26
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
- Stop: surface after.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.26 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -315.328 | 8 | 1.492 / 57.1 | asphere |
| 2 | -169.809 | 35.138 | air | asphere |
| 3 | 70.326 | 19.5 | 1.526 / 60 |  |
| 4 | -270.522 | 12.912 | air |  |
| 5 | 236.802 | 9 | 1.492 / 57.1 | asphere |
| 6 | -232.758 | 47.919 | air | asphere |
| 7 | -39.507 | 3.5 | 1.586 / 34 | asphere |
| 8 | -42 | 7 | 1.417 / 50 |  |
| 9 | infinity | -5.351721 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | -1.877E-06 | 4.169E-10 | 4.372E-13 | -2.819E-16 | 9.486E-20 | -1.511E-23 |
| 2 | 0 | -1.237E-06 | 7.071E-10 | -2.489E-15 | 1.034E-16 | -7.923E-20 | 1.838E-23 |
| 5 | 0 | 1.231E-06 | 6.586E-10 | 4.893E-13 | 1.141E-17 | -1.471E-19 | 1.252E-22 |
| 6 | -1 | 1.683E-06 | 1.407E-09 | -1.069E-14 | 1.236E-16 | 4.008E-20 | 1.138E-22 |
| 7 | 0.01 | -7.644E-06 | 1.287E-08 | -1.152E-11 | 6.381E-15 | -2.734E-18 | 7.962E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.03 | mm | 0.76 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant -1 stands in the table under the surfaces 1, 2 and 5 without a visible column.
  It is taken for surface 1. For the light on the axis it makes hardly a difference.
- Between the last lens and the tube is a cooling liquid with an index of about 1.41.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 78.2 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
