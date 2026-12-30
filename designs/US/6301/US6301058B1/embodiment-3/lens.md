# Projection lens, 13 elements, 0.99936 to 1.0004 mm

- lens: US6301058B1/embodiment-3
- source: US6301058B1
- example: Embodiment 3, table 3, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.99936 to 1.0004
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens". It has 13
elements with spherical surfaces only. The focal length is 0.99936 to 1.0004 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | d8 | d10 | d25 |
|---|---|---|---|---|---|---|
| 1 | 1.0004 | not given | infinity | 0.997 | 0.677 | 0.01525496 |
| 2 | 0.99936 | -0.013 | 75.05 | 1.011 | 0.653 | 0.01554338 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.846 | 0.412 | 1.713 / 53.9 | element 1 |
| 2 | 4.236 | 0.027 | air |  |
| 3 | 1.438 | 0.124 | 1.834 / 37.3 | element 2 |
| 4 | 0.897 | 0.196 | air |  |
| 5 | 1.617 | 0.124 | 1.834 / 37.3 | element 3 |
| 6 | 0.861 | 0.234 | air |  |
| 7 | infinity | 0.11 | 1.84666 / 23.8 | element 4 |
| 8 | 1.196 | d8 | air |  |
| 9 | 6.172 | 0.165 | 1.74077 / 27.8 | element 5 |
| 10 | -3.363 | d10 | air |  |
| 11 | infinity | 0.192 | 1.497 / 81.6 | element 6 |
| 12 | -2.013 | 0.772 | air |  |
| 13 | 2.801 | 0.247 | 1.84665 / 23.8 | element 7 |
| 14 | -1.514 | 0.096 | 1.834 / 37.3 | element 8 |
| 15 | 1.514 | 0.161 | air |  |
| 16 | 22.87 | 0.384 | 1.497 / 81.6 | element 9 |
| 17 | -0.774 | 0.096 | 1.84666 / 23.8 | element 10 |
| 18 | -1.689 | 0.298 | air |  |
| 19 | 10.512 | 0.357 | 1.497 / 81.6 | element 11 |
| 20 | -1.476 | 0.38 | air |  |
| 21 | 10.512 | 0.357 | 1.497 / 81.6 | element 12 |
| 22 | -1.476 | 0.124 | 1.84665 / 23.8 | element 13 |
| 23 | -2.715 | 0.768 | air |  |
| 24 | infinity | 1.276 | 1.51633 / 64.1 | prisms and glass plates as one block |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2 | magnification | position 2 | -0.013 |  | 6.5e-05 | printed | Embodiment 3, table 3, in text.md |
| f_group1 | focal length of group 1 divided by the focal length of the lens | surfaces 1 to 8 | -0.94 |  | 0.012 | printed | below table 3 in text.md |
| f_group4 | focal length of group 4 divided by the focal length of the lens | surfaces 16 to 25, position 1 | 1.87 |  | 0.02 | printed | below table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1. The spaces of position 2 are printed for a magnification
  of -0.013. The object distance there is calculated from that number.
- The table was read by an AI from the text of the patent and traced before it was taken.
