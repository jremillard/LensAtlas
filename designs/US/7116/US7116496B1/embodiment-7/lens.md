# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 7

- lens: US7116496B1/embodiment-7
- source: US7116496B1
- example: Table 7, in text.md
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
| 1 | sphere | infinity | 80 | 1.627429 |  |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 71 | 1.474541 |  |
| 4 | even asphere | -153.095 | 1 | air |  |
| 5 | even asphere | -153.074 | 116 | 1.636044 |  |
| 6 | sphere | -264.195 | 0 | air |  |
| 7 | sphere | -264.195 | 65 | 1.474541 |  |
| 8 | sphere | -316.63 | 863.0012 | air |  |
| 9 | even asphere | -1202.214 | -863.0012 | mirror | concave mirror, stop |
| 10 | sphere | -316.63 | -65 | 1.474541 | way back |
| 11 | sphere | -264.195 | 0 | air | way back |
| 12 | sphere | -264.195 | -116 | 1.636044 | way back |
| 13 | even asphere | -153.074 | -1 | air | way back |
| 14 | even asphere | -153.095 | -71 | 1.474541 | way back |
| 15 | sphere | infinity | 0 | air | way back |
| 16 | sphere | infinity | -80 | 1.627429 | way back |
| 17 | sphere | infinity | -4 | air | way back |
| 18 | sphere | infinity |  |  | image |

The number in the material column is the index at 365 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 5.38198E-09 | -1.44457E-12 | 1.28028E-16 | -7.13994E-21 | 1.10289E-25 |
| 5 | 0 | 3.73814E-09 | -1.07614E-12 | 9.47977E-17 | -5.34396E-21 | 8.21139E-26 |
| 9 | 0 | -6.48814E-13 | -4.32686E-20 | -7.28682E-24 | 4.90634E-29 | 0 |
| 13 | 0 | 3.73814E-09 | -1.07614E-12 | 9.47977E-17 | -5.34396E-21 | 8.21139E-26 |
| 14 | 0 | 5.38198E-09 | -1.44457E-12 | 1.28028E-16 | -7.13994E-21 | 1.10289E-25 |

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
- Index at 365 nm: calculated from the glass names of the table (BSM51Y, Fused Silica, PBM8Y). The
  lens is made for several lines of mercury.
- Aperture and field: the patent gives ranges, and the largest NA belongs to the smallest field. NA
  0.34 with field heights up to 66 mm is used.
- With NA 0.34 the path difference on the axis is 0.0089 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
