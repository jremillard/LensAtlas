# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.2, table 2

- lens: US7148953B2/table-2
- source: US7148953B2
- example: Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.2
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

## System

- Object at a distance of 4.6157 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.2.
- Field: image heights up to 42.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 50 | 1.619842 | BSM51Y |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 29.0446 | 1.469613 | Fused Silica |
| 4 | sphere | -90.043 | 0 | air |  |
| 5 | sphere | -90.043 | 137.1307 | 1.550548 | PBL6Y |
| 6 | sphere | -215.953 | 579.2098 | air |  |
| 7 | sphere | -799.517 | -579.2098 | mirror | concave mirror, stop |
| 8 | sphere | -215.953 | -137.1307 | 1.550548 | PBL6Y, way back |
| 9 | sphere | -90.043 | 0 | air |  |
| 10 | sphere | -90.043 | -29.0446 | 1.469613 | Fused Silica, way back |
| 11 | sphere | infinity | 0 | air |  |
| 12 | sphere | infinity | -50 | 1.619842 | BSM51Y, way back |
| 13 | sphere | infinity | -4.6157 | air |  |
| 14 | sphere | infinity |  |  | image |

The number in the material column is the index at 404.7 nm. A mirror sends the light back into the
material in front of it.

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
- Index at 404.7 nm: calculated from the glass names of the table (BSM51Y, Fused Silica, PBL6Y). The
  lens is made for 365.0, 404.7 and 435.8 nm together.
- With NA 0.2 the path difference on the axis is 0.0029 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
