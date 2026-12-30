# Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 193.3 nm, table 4

- lens: US6863403B2/table-4
- source: US6863403B2
- example: Table 4, in text.md
- type: lithography, mirrors and lenses
- elements: 6
- surfaces: sphere, mirror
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
| 4 | sphere | -137.984 | 5.7288 | air |  |
| 5 | sphere | -116.193 | 77.8 | 1.560289 | fused silica |
| 6 | sphere | -158.614 | 13.8279 | air |  |
| 7 | sphere | -1852.115 | 38 | 1.501436 | calcium fluoride |
| 8 | sphere | -515.57 | 1.5 | air |  |
| 9 | sphere | -3516.377 | 38 | 1.560289 | fused silica |
| 10 | sphere | 3090.388 | 293.6497 | air |  |
| 11 | sphere | -543.13 | -293.6497 | mirror | concave mirror, stop |
| 12 | sphere | 3090.388 | -38 | 1.560289 | fused silica, way back |
| 13 | sphere | -3516.377 | -1.5 | air |  |
| 14 | sphere | -515.57 | -38 | 1.501436 | calcium fluoride, way back |
| 15 | sphere | -1852.115 | -13.8279 | air |  |
| 16 | sphere | -158.614 | -77.8 | 1.560289 | fused silica, way back |
| 17 | sphere | -116.193 | -5.7288 | air |  |
| 18 | sphere | -137.984 | -43.9936 | 1.501436 | calcium fluoride, way back |
| 19 | sphere | infinity | 0 | air |  |
| 20 | sphere | infinity | -34 | 1.501436 | calcium fluoride, prism, way back |
| 21 | sphere | infinity | -3.5 | air |  |
| 22 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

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
