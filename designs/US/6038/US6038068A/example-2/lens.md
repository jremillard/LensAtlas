# US6038068A, example 2: lens for the prime focus of an 8.2 m telescope

- lens: US6038068A/example-2
- source: US6038068A
- example: Numerical example 2, in text.md
- type: telescope
- elements: 7
- surfaces: sphere, even asphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15106.0
- f_number: 1.84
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
| 1 | conic | -30000 | -14139.51204 | mirror | main mirror, stop |
| 2 | sphere | -374.63855 | -56 | 1.516330 / 64.15 |  |
| 3 | sphere | -371.45054 | -444.06776 | air |  |
| 4 | sphere | -4250.21858 | -16 | 1.516330 / 64.15 |  |
| 5 | even asphere | -241.35951 | -104.103 | air |  |
| 6 | sphere | infinity | -15 | 1.589206 / 41.08 | atmospheric dispersion corrector |
| 7 | sphere | -900 | -30 | 1.589129 / 61.18 |  |
| 8 | sphere | infinity | -10 | air |  |
| 9 | even asphere | -313.20291 | -46 | 1.569069 / 71.30 |  |
| 10 | sphere | 1160.8609 | -165 | air |  |
| 11 | sphere | infinity | -15 | 1.516330 / 64.15 | filter or window |
| 12 | sphere | infinity | -0.9597322 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.00835 | 0 | 0 | 0 | 0 |
| 5 | 0 | 2.2973E-09 | 8.2569E-15 | -2.0542E-19 | 1.1832E-23 |
| 9 | 0 | 3.0425E-09 | 6.5526E-15 | -9.2017E-20 | 9.3266E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15106 | mm | 60.4 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs from the mirror back towards the sky. The table counts all distances and radii
  along the light; here distances behind the mirror are negative, and the radii and aspheric terms
  of the lenses have the other sign.
- The widths printed in the table: main mirror 8200 mm, largest lens 545.594 mm.
- The table does not print the distance to the image. The other example has 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
