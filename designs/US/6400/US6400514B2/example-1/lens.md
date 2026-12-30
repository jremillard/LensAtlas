# Endoscope objective with adjustable field curvature, example 1

- lens: US6400514B2/example-1
- source: US6400514B2
- example: Example 1, table 1, in text.md
- type: endoscope
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective by Fuji Photo Optical for the tip of an endoscope. Two groups move inside. At close
distance they can take several positions with the same focus in the middle but another curvature of
the field, so that hollow or bulging tissue is sharp up to the edge.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Numerical aperture at the object 0.01.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d4 | d7 | d10 |
|---|---|---|---|---|
| 1 | 13 | 0.8 | 0.8 | 0.8266 |
| 2 | 4 | 0.4 | 0.619 | 1.4076 |
| 3 | 4 | 0.7 | 0.558 | 1.1686 |
| 4 | 4 | 1 | 0.435 | 0.9916 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.88300 / 40.9 |  |
| 2 | 1.175 | 0.42 | air |  |
| 3 | 4.059 | 1.18 | 1.80518 / 25.4 |  |
| 4 | infinity | d4 | air |  |
| 5 | infinity | 0.04 | air | stop |
| 6 | infinity | 1.2 | 1.71301 / 53.9 |  |
| 7 | -2.128 | d7 | air |  |
| 8 | infinity | 0.4 | 1.80518 / 25.4 |  |
| 9 | 2.784 | 1.07 | 1.71301 / 53.9 |  |
| 10 | -2.784 | d10 | air |  |
| 11 | infinity | 3 | 1.55920 / 53.9 |  |
| 12 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | image distance from the last surface | position 1 | 0 |  | 0.003 | printed | table 1: the picture lies on the last face |
| image_2 | image distance from the last surface | position 2 | 0 |  | 0.003 | printed | table 1: the picture lies on the last face |
| image_3 | image distance from the last surface | position 3 | 0 |  | 0.003 | printed | table 1: the picture lies on the last face |
| image_4 | image distance from the last surface | position 4 | 0 |  | 0.003 | printed | table 1: the picture lies on the last face |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions: 1 is the normal state, 2 to 4 are the positions a, b and c at close distance.
- Image: on the back face of the last glass block. The table gives it there at all four positions,
  which proves it.
- Lengths: the text says that the data are scaled to the focal length of the whole lens; no unit is
  printed. The table gives focal lengths of 1.24 to 1.51.
- Aperture and field: not printed. The aperture is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
