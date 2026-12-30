# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.4, table 7

- lens: US7148953B2/table-7
- source: US7148953B2
- example: Table 7, in text.md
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

- Object at a distance of 4.2347 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.4.
- Field: image heights up to 36.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 85 | 1.605292 | SK5 |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 27.5 | 1.476243 | FK3 |
| 4 | sphere | -104.213 | 0 | air |  |
| 5 | sphere | -104.213 | 74 | 1.569049 | LLF1 |
| 6 | sphere | -182.614 | 2.5 | air |  |
| 7 | sphere | -172.827 | 55.9368 | 1.606668 | LF5 |
| 8 | sphere | -222.705 | 650.829 | air |  |
| 9 | even asphere | -900.612 | -650.829 | mirror | concave mirror, stop |
| 10 | sphere | -222.705 | -55.9368 | 1.606668 | LF5, way back |
| 11 | sphere | -172.827 | -2.5 | air |  |
| 12 | sphere | -182.614 | -74 | 1.569049 | LLF1, way back |
| 13 | sphere | -104.213 | 0 | air |  |
| 14 | sphere | -104.213 | -27.5 | 1.476243 | FK3, way back |
| 15 | sphere | infinity | 0 | air |  |
| 16 | sphere | infinity | -85 | 1.605292 | SK5, way back |
| 17 | sphere | infinity | -4.2347 | air |  |
| 18 | sphere | infinity |  |  | image |

The number in the material column is the index at 404.7 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.50626E-12 | -3.53983E-19 | -7.98769E-24 | 1.0354E-28 |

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
- Index at 404.7 nm: calculated from the glass names of the table (FK3, LF5, LLF1, SK5). The lens is
  made for 365.0, 404.7 and 435.8 nm together.
- With NA 0.4 the path difference on the axis is 0.0099 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
