# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 193.3 nm, table 5

- lens: US6863403B2/table-5
- source: US6863403B2
- example: Table 5, in text.md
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
The light passes a prism and four lenses of fused silica and calcium fluoride, turns back at a
concave mirror and passes them again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3.5 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.435.
- Field: image heights up to 23.2.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 34 | 1.501436 | calcium fluoride, prism |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | infinity | 43.9936 | 1.501436 | calcium fluoride |
| 4 | sphere | -138.821 | 6.2692 | air |  |
| 5 | sphere | -116.466 | 77.8 | 1.560289 | fused silica |
| 6 | sphere | -158.824 | 2.0521 | air |  |
| 7 | sphere | -1391.235 | 38 | 1.501436 | calcium fluoride |
| 8 | sphere | -457.136 | 1.5 | air |  |
| 9 | sphere | -2126.796 | 38 | 1.560289 | fused silica |
| 10 | sphere | 5607.105 | 304.8851 | air |  |
| 11 | even asphere | -543.641 | -304.8851 | mirror | concave mirror, stop |
| 12 | sphere | 5607.105 | -38 | 1.560289 | fused silica, way back |
| 13 | sphere | -2126.796 | -1.5 | air |  |
| 14 | sphere | -457.136 | -38 | 1.501436 | calcium fluoride, way back |
| 15 | sphere | -1391.235 | -2.0521 | air |  |
| 16 | sphere | -158.824 | -77.8 | 1.560289 | fused silica, way back |
| 17 | sphere | -116.466 | -6.2692 | air |  |
| 18 | sphere | -138.821 | -43.9936 | 1.501436 | calcium fluoride, way back |
| 19 | sphere | infinity | 0 | air |  |
| 20 | sphere | infinity | -34 | 1.501436 | calcium fluoride, prism, way back |
| 21 | sphere | infinity | -3.5 | air |  |
| 22 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 1.14297E-12 | 1.5138E-17 | 1.57864E-23 | 5.81245E-27 |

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
- The patent names the glasses only. Indexes used at 193.3 nm: fused silica 1.560289, calcium
  fluoride 1.501436.
- The table was read by an AI from the text of the patent and traced before it was taken.
