# Projection lens, 13 elements, 1.0029 to 1.003 mm

- lens: US6301058B1/embodiment-2
- source: US6301058B1
- example: Embodiment 2, table 2, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.0029 to 1.003
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens". It has 13
elements with spherical surfaces only. The focal length is 1.0029 to 1.003 mm. The table gives 2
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

| position | focal length | magnification | object distance | d8 | d10 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1.0029 | not given | infinity | 0.354 | 0.929 | 0.224 | -0.0232235 |
| 2 | 1.003 | -0.013 | 75.105 | 0.37 | 0.91 | 0.227 | -0.02228841 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.189 | 0.437 | 1.713 / 53.9 | element 1 |
| 2 | 5.223 | 0.044 | air |  |
| 3 | 1.517 | 0.217 | 1.834 / 37.3 | element 2 |
| 4 | 0.928 | 0.227 | air |  |
| 5 | 1.786 | 0.165 | 1.834 / 37.3 | element 3 |
| 6 | 0.867 | 0.232 | air |  |
| 7 | -24.58 | 0.136 | 1.84665 / 23.8 | element 4 |
| 8 | 1.211 | d8 | air |  |
| 9 | infinity | 0.21 | 1.84665 / 23.8 | element 5 |
| 10 | -2.622 | d10 | air |  |
| 11 | infinity | 0.274 | 1.497 / 81.6 | element 6 |
| 12 | -1.437 | 0.835 | air |  |
| 13 | 2.321 | 0.255 | 1.84665 / 23.8 | element 7 |
| 14 | -1.582 | 0.158 | 1.834 / 37.3 | element 8 |
| 15 | 1.582 | d15 | air |  |
| 16 | -18.802 | 0.355 | 1.497 / 81.6 | element 9 |
| 17 | -0.9 | 0.149 | 1.84665 / 23.8 | element 10 |
| 18 | -1.791 | 0.182 | air |  |
| 19 | 3.342 | 0.432 | 1.497 / 81.6 | element 11 |
| 20 | -1.788 | 0.004 | air |  |
| 21 | 5.712 | 0.373 | 1.497 / 81.6 | element 12 |
| 22 | -1.535 | 0.166 | 1.84665 / 23.8 | element 13 |
| 23 | -3.988 | 0.748 | air |  |
| 24 | infinity | 1.321 | 1.51633 / 64.1 | prisms and glass plates as one block |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2 | magnification | position 2 | -0.013 |  | 6.5e-05 | printed | Embodiment 2, table 2, in text.md |
| f_group1 | focal length of group 1 divided by the focal length of the lens | surfaces 1 to 8 | -0.9 |  | 0.012 | printed | below table 2 in text.md |
| f_group4 | focal length of group 4 divided by the focal length of the lens | surfaces 16 to 25, position 1 | 1.79 |  | 0.02 | printed | below table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1. The spaces of position 2 are printed for a magnification
  of -0.013. The object distance there is calculated from that number.
- The table was read by an AI from the text of the patent and traced before it was taken.
