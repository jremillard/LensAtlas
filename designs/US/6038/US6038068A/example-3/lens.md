# US6038068A, example 3: lens for the prime focus of an 8.2 m telescope

- lens: US6038068A/example-3
- source: US6038068A
- example: Numerical example 3, in text.md
- type: telescope
- elements: 9
- surfaces: sphere, even asphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15312.98
- f_number: 1.87
- half_field_deg: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

The main mirror of a large telescope (8.2 m wide, slightly hyperbolic) and a group of lenses near
its focus. The lenses make the picture sharp over a field of half a degree. A cemented pair in the
middle can be shifted sideways to cancel the color smear of the air when the telescope looks at a
low angle.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 0.25 degrees.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -30000 | -14211.98754 | mirror | main mirror, stop |
| 2 | sphere | -325.03089 | -56 | 1.516330 / 64.15 |  |
| 3 | sphere | -318.86167 | -381.51365 | air |  |
| 4 | sphere | -13552.38382 | -16 | 1.516330 / 64.15 |  |
| 5 | even asphere | -221.89367 | -68.26377 | air |  |
| 6 | sphere | infinity | -30 | 1.603419 / 38.01 | atmospheric dispersion corrector |
| 7 | sphere | 900 | -14 | 1.603112 / 60.70 |  |
| 8 | sphere | infinity | -9.65481 | air |  |
| 9 | sphere | -1202.74976 | -15 | 1.620040 / 36.26 |  |
| 10 | sphere | -454.94325 | -30.07215 | 1.516330 / 64.15 |  |
| 11 | sphere | 5719.60207 | -1 | air |  |
| 12 | even asphere | -297.48663 | -46.46515 | 1.496998 / 81.61 |  |
| 13 | sphere | 1235.65592 | -165 | air |  |
| 14 | sphere | infinity | -15 | 1.516330 / 64.15 | filter or window |
| 15 | sphere | infinity | -0.4553504 | air |  |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.00835 | 0 | 0 | 0 | 0 |
| 5 | 0 | 9.2431E-10 | -1.0334E-19 | -1.6536E-19 | -2.8329E-29 |
| 12 | 0 | -5.7514E-10 | -3.3456E-14 | -9.7217E-19 | -1.3405E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15312.98 | mm | 61.3 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs from the mirror back towards the sky. The table counts all distances and radii
  along the light; here distances behind the mirror are negative, and the radii and aspheric terms
  of the lenses have the other sign.
- The widths printed in the table: main mirror 8200 mm, largest lens 504.651 mm.
- The table does not print the distance to the image. The other example has 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
