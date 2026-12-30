# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.4, table 4B

- lens: US7148953B2/table-4b
- source: US7148953B2
- example: Table 4B, in text.md
- type: lithography, mirrors and lenses
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.4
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

- Object at a distance of 3 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.4.
- Field: image heights up to 38.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 50 | 1.555277 | BAK2 |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 49.75 | 1.469613 | Fused Silica |
| 4 | sphere | -100.736 | 0 | air |  |
| 5 | sphere | -100.736 | 81.055 | 1.550548 | PBL6Y |
| 6 | sphere | -196.221 | 0 | air |  |
| 7 | sphere | -196.221 | 58 | 1.606691 | PBL25Y |
| 8 | sphere | -239.346 | 658.1974 | air |  |
| 9 | even asphere | -900.012 | -658.1974 | mirror | concave mirror, stop |
| 10 | sphere | -239.346 | -58 | 1.606691 | PBL25Y, way back |
| 11 | sphere | -196.221 | 0 | air |  |
| 12 | sphere | -196.221 | -81.055 | 1.550548 | PBL6Y, way back |
| 13 | sphere | -100.736 | 0 | air |  |
| 14 | sphere | -100.736 | -49.75 | 1.469613 | Fused Silica, way back |
| 15 | sphere | infinity | 0 | air |  |
| 16 | sphere | infinity | -50 | 1.555277 | BAK2, way back |
| 17 | sphere | infinity | -3 | air |  |
| 18 | sphere | infinity |  |  | image |

The number in the material column is the index at 404.7 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 2.47539E-14 | 1.58381E-18 | -7.24502E-24 | 1.04881E-28 |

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
- Index at 404.7 nm: calculated from the glass names of the table (BAK2, Fused Silica, PBL25Y,
  PBL6Y). The lens is made for 365.0, 404.7 and 435.8 nm together.
- With NA 0.4 the path difference on the axis is 0.01 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
