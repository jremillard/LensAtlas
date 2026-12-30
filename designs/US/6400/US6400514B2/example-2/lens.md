# Endoscope objective with adjustable field curvature, example 2

- lens: US6400514B2/example-2
- source: US6400514B2
- example: Example 2, table 2, in text.md
- type: endoscope
- elements: 10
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
- Stop: surface 10.
- Numerical aperture at the object 0.01.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d5 | d7 | d10 |
|---|---|---|---|---|
| 1 | 15 | 0.8 | 0.2 | 0.8 |
| 2 | 4 | 0.5 | 0.689 | 0.611 |
| 3 | 4 | 0.8 | 0.5335 | 0.4665 |
| 4 | 4 | 1 | 0.445 | 0.355 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.88300 / 40.9 |  |
| 2 | 0.936 | 0.566 | air |  |
| 3 | -35.931 | 0.4 | 1.80518 / 25.4 |  |
| 4 | 1.175 | 1.201 | 1.80440 / 39.6 |  |
| 5 | -3.212 | d5 | air |  |
| 6 | 7.978 | 0.603 | 1.80440 / 39.6 |  |
| 7 | -2.744 | d7 | air |  |
| 8 | 3.604 | 0.4 | 1.80400 / 46.6 |  |
| 9 | 1.299 | 0.24 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 3.874 | 1.5 | 1.71301 / 53.9 |  |
| 12 | -1.989 | 0.45 | 1.80518 / 25.4 |  |
| 13 | 11.175 | 0.1 | air |  |
| 14 | 3.333 | 1.2 | 1.72917 / 54.7 |  |
| 15 | -8.808 | 0.88 | air |  |
| 16 | infinity | 2.8 | 1.55920 / 53.9 |  |
| 17 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 18 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | image distance from the last surface | position 1 | 0 |  | 0.017 | printed | table 2: the picture lies on the last face |
| image_2 | image distance from the last surface | position 2 | 0 |  | 0.017 | printed | table 2: the picture lies on the last face |
| image_3 | image distance from the last surface | position 3 | 0 |  | 0.017 | printed | table 2: the picture lies on the last face |
| image_4 | image distance from the last surface | position 4 | 0 |  | 0.017 | printed | table 2: the picture lies on the last face |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions: 1 is the normal state, 2 to 4 are the positions a, b and c at close distance.
- Image: on the back face of the last glass block. The table gives it there at all four positions,
  which proves it.
- Lengths: the text says that the data are scaled to the focal length of the whole lens; no unit is
  printed. The table gives focal lengths of 1.51 to 1.73.
- Aperture and field: not printed. The aperture is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
