# US6038068A, example 1: lens for the prime focus of an 8.2 m telescope

- lens: US6038068A/example-1
- source: US6038068A
- example: Numerical example 1, in text.md
- type: telescope
- elements: 7
- surfaces: sphere, even asphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15602.5
- f_number: 1.93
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
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -30000 | -14127 | mirror | main mirror, stop |
| 2 | sphere | -388.46602 | -56 | 1.516330 / 64.15 |  |
| 3 | sphere | -390.02138 | -428.4 | air |  |
| 4 | sphere | -1158.43358 | -16 | 1.516330 / 64.15 |  |
| 5 | even asphere | -251.2713 | -144.3 | air |  |
| 6 | sphere | 956 | -14 | 1.567322 / 42.83 | atmospheric dispersion corrector |
| 7 | sphere | infinity | -30 | 1.569069 / 71.30 |  |
| 8 | sphere | 1000 | -10 | air |  |
| 9 | even asphere | -331.43254 | -41 | 1.516330 / 64.15 |  |
| 10 | sphere | 1890.05289 | -165 | air |  |
| 11 | sphere | infinity | -15 | 1.516330 / 64.15 | filter or window |
| 12 | sphere | infinity | -1.00006 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.00835 | 0 | 0 | 0 | 0 |
| 5 | 0 | 1.0857E-09 | 2.7514E-15 | -8.5727E-20 | 4.5254E-24 |
| 9 | 0 | 2.0723E-09 | 2.0978E-16 | 5.1666E-19 | -3.6646E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15602.5 | mm | 62.4 | printed | table |
| bf | distance from the last surface to the image |  | 1.00006 | mm | 0.05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs from the mirror back towards the sky. The table counts all distances and radii
  along the light; here distances behind the mirror are negative, and the radii and aspheric terms
  of the lenses have the other sign.
- The widths printed in the table: main mirror 8200 mm, largest lens 553.532 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
