# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.18, table 6

- lens: US7148953B2/table-6
- source: US7148953B2
- example: Table 6, in text.md
- type: lithography, mirrors and lenses
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.18
- wavelength_um: 0.4047
- reading: AI

## Description

A lens for steppers that copy the mask at its own size with the blue, violet and ultraviolet lines
of mercury (436, 405 and 365 nm), by Ultratech, from the patent "Apochromatic unit-magnification
projection optical system". The light passes a prism and a cemented group of lenses, turns back at a
concave mirror and passes them again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 404.7 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 7.8384 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.18.
- Field: image heights up to 80.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80 | 1.619842 | BSM51Y |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 88.7335 | 1.469613 | Fused Silica |
| 4 | sphere | -149.388 | 0 | air |  |
| 5 | sphere | -149.388 | 67.01 | 1.590643 | PBL26Y |
| 6 | sphere | -187.024 | 0 | air |  |
| 7 | sphere | -187.024 | 96 | 1.550548 | PBL6Y |
| 8 | even asphere | -325.747 | 860.4965 | air |  |
| 9 | sphere | -1201.595 | -860.4965 | mirror | concave mirror, stop |
| 10 | even asphere | -325.747 | -96 | 1.550548 | PBL6Y, way back |
| 11 | sphere | -187.024 | 0 | air |  |
| 12 | sphere | -187.024 | -67.01 | 1.590643 | PBL26Y, way back |
| 13 | sphere | -149.388 | 0 | air |  |
| 14 | sphere | -149.388 | -88.7335 | 1.469613 | Fused Silica, way back |
| 15 | sphere | infinity | 0 | air |  |
| 16 | sphere | infinity | -80 | 1.619842 | BSM51Y, way back |
| 17 | sphere | infinity | -7.8384 | air |  |
| 18 | sphere | infinity |  |  | image |

The number in the material column is the index at 404.7 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 4.53792E-11 | -1.91471E-15 | 1.37211E-19 | -2.85379E-24 |
| 10 | 0 | 4.53792E-11 | -1.91471E-15 | 1.37211E-19 | -2.85379E-24 |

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
- Index at 404.7 nm: calculated from the glass names of the table (BSM51Y, Fused Silica, PBL26Y,
  PBL6Y). The lens is made for 365.0, 404.7 and 435.8 nm together.
- With NA 0.18 the path difference on the axis is 0.057 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
