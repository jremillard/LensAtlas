# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 1

- lens: US7116496B1/embodiment-1
- source: US7116496B1
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 4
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

- Object at a distance of 5.304 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.34.
- Field: image heights up to 66.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80 | 1.627429 |  |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 68 | 1.474541 |  |
| 4 | even asphere | -150.394 | 1 | air |  |
| 5 | sphere | -150.417 | 184.8479 | 1.579311 |  |
| 6 | even asphere | -324.61 | 860.8484 | air |  |
| 7 | even asphere | -1200.444 | -860.8484 | mirror | concave mirror, stop |
| 8 | even asphere | -324.61 | -184.8479 | 1.579311 | way back |
| 9 | sphere | -150.417 | -1 | air | way back |
| 10 | even asphere | -150.394 | -68 | 1.474541 | way back |
| 11 | sphere | infinity | 0 | air | way back |
| 12 | sphere | infinity | -80 | 1.627429 | way back |
| 13 | sphere | infinity | -5.304 | air | way back |
| 14 | sphere | infinity |  |  | image |

The number in the material column is the index at 365 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 4.59626E-10 | -8.87321E-15 | 2.79771E-20 | 7.00047E-23 | -7.87543E-27 |
| 6 | 0 | -3.68142E-11 | 1.06325E-15 | -6.0262E-20 | 2.04254E-24 | -2.37962E-29 |
| 7 | 0 | -2.91291E-13 | 1.45193E-19 | -6.47718E-24 | 4.88039E-29 | 0 |
| 8 | 0 | -3.68142E-11 | 1.06325E-15 | -6.0262E-20 | 2.04254E-24 | -2.37962E-29 |
| 10 | 0 | 4.59626E-10 | -8.87321E-15 | 2.79771E-20 | 7.00047E-23 | -7.87543E-27 |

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
- Index at 365 nm: calculated from the glass names of the table (BSM51Y, Fused Silica, PBL1Y). The
  lens is made for several lines of mercury.
- Aperture and field: the patent gives ranges, and the largest NA belongs to the smallest field. NA
  0.34 with field heights up to 66 mm is used.
- With NA 0.34 the path difference on the axis is 0.018 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
