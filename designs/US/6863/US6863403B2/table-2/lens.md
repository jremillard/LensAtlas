# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 248.34 nm, table 2

- lens: US6863403B2/table-2
- source: US6863403B2
- example: Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.435
- wavelength_um: 0.24834
- reading: AI

## Description

A lens for steppers that copy the mask at its own size with deep ultraviolet light, by Ultratech.
The light passes a prism and four lenses of fused silica and calcium fluoride, turns back at a
concave mirror and passes them again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 248.34 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5.4824 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.435.
- Field: image heights up to 23.2.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 34 | 1.467910 | calcium fluoride, prism |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 28.3056 | 1.467910 | calcium fluoride |
| 4 | sphere | -114.898 | 4.4701 | air |  |
| 5 | sphere | -101.751 | 77.8 | 1.508400 | fused silica |
| 6 | sphere | -145.446 | 1.6688 | air |  |
| 7 | sphere | -647.352 | 38 | 1.467910 | calcium fluoride |
| 8 | sphere | -447.517 | 1.5 | air |  |
| 9 | sphere | -1817.472 | 38 | 1.508400 | fused silica |
| 10 | sphere | -5113.783 | 310.7731 | air |  |
| 11 | even asphere | -531.928 | -310.7731 | mirror | concave mirror, stop |
| 12 | sphere | -5113.783 | -38 | 1.508400 | fused silica, way back |
| 13 | sphere | -1817.472 | -1.5 | air |  |
| 14 | sphere | -447.517 | -38 | 1.467910 | calcium fluoride, way back |
| 15 | sphere | -647.352 | -1.6688 | air |  |
| 16 | sphere | -145.446 | -77.8 | 1.508400 | fused silica, way back |
| 17 | sphere | -101.751 | -4.4701 | air |  |
| 18 | sphere | -114.898 | -28.3056 | 1.467910 | calcium fluoride, way back |
| 19 | sphere | infinity | 0 | air |  |
| 20 | sphere | infinity | -34 | 1.467910 | calcium fluoride, prism, way back |
| 21 | sphere | infinity | -5.4824 | air |  |
| 22 | sphere | infinity |  |  | image |

The number in the material column is the index at 248.34 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 5.90655E-12 | 8.61447E-17 | 5.86675E-22 | 8.42714E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent ends at the mirror. The way back through the same surfaces was added here.
- Straight drawing: two prisms fold the light to the mask and to the wafer. In the table they are
  one plate of glass, as in the patent.
- The patent names the glasses only. Indexes used at 248.34 nm: fused silica 1.5084, calcium
  fluoride 1.46791.
- The table was read by an AI from the text of the patent and traced before it was taken.
