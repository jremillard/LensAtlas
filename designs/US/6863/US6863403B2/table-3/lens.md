# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 193.3 nm, table 3

- lens: US6863403B2/table-3
- source: US6863403B2
- example: Table 3, in text.md
- type: lithography, mirrors and lenses
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.435
- wavelength_um: 0.1933
- reading: AI

## Description

A lens for steppers that copy the mask at its own size with deep ultraviolet light, by Ultratech.
The light passes a prism and four lenses of fused silica, turns back at a concave mirror and passes
them again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.435.
- Field: image heights up to 23.2.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 34 | 1.560289 | fused silica, prism |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 43.9936 | 1.560289 | fused silica |
| 4 | sphere | -137.305 | 4.3078 | air |  |
| 5 | sphere | -116.108 | 77.8 | 1.560289 | fused silica |
| 6 | sphere | -161.314 | 1.5 | air |  |
| 7 | sphere | -481.652 | 38 | 1.560289 | fused silica |
| 8 | sphere | -395.742 | 1.5002 | air |  |
| 9 | sphere | -1012.08 | 38 | 1.560289 | fused silica |
| 10 | sphere | -1266.111 | 306.8983 | air |  |
| 11 | even asphere | -544.016 | -306.8983 | mirror | concave mirror, stop |
| 12 | sphere | -1266.111 | -38 | 1.560289 | fused silica, way back |
| 13 | sphere | -1012.08 | -1.5002 | air |  |
| 14 | sphere | -395.742 | -38 | 1.560289 | fused silica, way back |
| 15 | sphere | -481.652 | -1.5 | air |  |
| 16 | sphere | -161.314 | -77.8 | 1.560289 | fused silica, way back |
| 17 | sphere | -116.108 | -4.3078 | air |  |
| 18 | sphere | -137.305 | -43.9936 | 1.560289 | fused silica, way back |
| 19 | sphere | infinity | 0 | air |  |
| 20 | sphere | infinity | -34 | 1.560289 | fused silica, prism, way back |
| 21 | sphere | infinity | -4 | air |  |
| 22 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 2.58962E-11 | 1.98197E-16 | 8.56012E-22 | 1.50805E-26 |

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
- The patent names the glasses only. Indexes used at 193.3 nm: fused silica 1.560289.
- The header of the table prints the wavelength as 93.3 nm. The text says 193.3 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
