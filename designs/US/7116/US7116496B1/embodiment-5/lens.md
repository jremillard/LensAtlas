# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 5

- lens: US7116496B1/embodiment-5
- source: US7116496B1
- example: Table 5, in text.md
- type: lithography, mirrors and lenses
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.34
- wavelength_um: 0.365
- reading: AI

## Description

A lens for steppers that copy the mask at its own size with the lines of mercury, by Ultratech, from
the patent "High NA large-field unit-magnification projection optical system". The light passes a
prism and a group of lenses, turns back at a concave mirror and passes them again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 365 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.34.
- Field: image heights up to 66.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80 | 1.612609 |  |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 60 | 1.535742 |  |
| 4 | even asphere | -169 | 1 | air |  |
| 5 | even asphere | -168.308 | 159 | 1.636044 |  |
| 6 | sphere | -328.667 | 0 | air |  |
| 7 | sphere | -328.667 | 85 | 1.474541 |  |
| 8 | sphere | -369.295 | 811.001 | air |  |
| 9 | even asphere | -1205.019 | -811.001 | mirror | concave mirror, stop |
| 10 | sphere | -369.295 | -85 | 1.474541 | way back |
| 11 | sphere | -328.667 | 0 | air | way back |
| 12 | sphere | -328.667 | -159 | 1.636044 | way back |
| 13 | even asphere | -168.308 | -1 | air | way back |
| 14 | even asphere | -169 | -60 | 1.535742 | way back |
| 15 | sphere | infinity | 0 | air | way back |
| 16 | sphere | infinity | -80 | 1.612609 | way back |
| 17 | sphere | infinity | -4 | air | way back |
| 18 | sphere | infinity |  |  | image |

The number in the material column is the index at 365 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 5.46967E-09 | -8.10529E-13 | 1.87242E-17 | -1.05341E-22 | 9.94673E-27 |
| 5 | 0 | 4.20887E-09 | -6.82822E-13 | 1.52374E-17 | -8.77226E-23 | 7.18721E-27 |
| 9 | 0 | 3.8396E-14 | 3.24431E-19 | 2.56074E-24 | -3.42429E-30 | 0 |
| 13 | 0 | 4.20887E-09 | -6.82822E-13 | 1.52374E-17 | -8.77226E-23 | 7.18721E-27 |
| 14 | 0 | 5.46967E-09 | -8.10529E-13 | 1.87242E-17 | -1.05341E-22 | 9.94673E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent ends at the mirror. The way back through the same surfaces was added here.
- Straight drawing: the prisms fold the light to the mask and to the wafer. In the table they are a
  plate of glass, as in the patent.
- Index at 365 nm: calculated from the glass names of the table (BAL35Y, BSL7Y, Fused Silica,
  PBM8Y). The lens is made for several lines of mercury.
- Aperture and field: the patent gives ranges, and the largest NA belongs to the smallest field. NA
  0.34 with field heights up to 66 mm is used.
- With NA 0.34 the path difference on the axis is 0.0051 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
