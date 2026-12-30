# Projection lens, 14 elements, 0.99489 to 1.0003 mm

- lens: US6301058B1/embodiment-1
- source: US6301058B1
- example: Embodiment 1, table 1, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.99489 to 1.0003
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle lens". It has 14
elements with spherical surfaces only. The focal length is 0.99489 to 1.0003 mm. The table gives 2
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

| position | focal length | magnification | object distance | d8 | d14 | d28 |
|---|---|---|---|---|---|---|
| 1 | 1.0003 | not given | infinity | 1.419 | 1.459 | 0.3211461 |
| 2 | 0.99489 | -0.013 | 73.97 | 1.437 | 1.435 | 0.3208091 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.263 | 0.649 | 1.713 / 53.9 | element 1 |
| 2 | 8.768 | 0.013 | air |  |
| 3 | 2.316 | 0.112 | 1.62041 / 60.3 | element 2 |
| 4 | 1.294 | 0.519 | air |  |
| 5 | 3.567 | 0.099 | 1.7725 / 49.6 | element 3 |
| 6 | 1.403 | 0.469 | air |  |
| 7 | -4.008 | 0.079 | 1.84666 / 23.9 | element 4 |
| 8 | 2.764 | d8 | air |  |
| 9 | -63.041 | 0.265 | 1.713 / 53.9 | element 5 |
| 10 | -2.688 | 0.01 | air |  |
| 11 | 3.624 | 0.228 | 1.84666 / 23.9 | element 6 |
| 12 | -73.945 | 0.15 | air |  |
| 13 | -4.782 | 0.082 | 1.72342 / 38 | element 7 |
| 14 | -8.705 | d14 | air |  |
| 15 | 1.329 | 0.066 | 1.84666 / 23.9 | element 8 |
| 16 | 1.027 | 0.268 | 1.48749 / 70.4 | element 9 |
| 17 | -3.739 | 0.06 | air |  |
| 18 | 1.287 | 0.056 | 1.5168 / 64.2 | element 10 |
| 19 | 0.86 | 0.474 | air |  |
| 20 | -1.032 | 0.069 | 1.84666 / 23.9 | element 11 |
| 21 | 2.471 | 0.385 | 1.48749 / 70.4 | element 12 |
| 22 | -1.454 | 0.01 | air |  |
| 23 | 5.158 | 0.412 | 1.62041 / 60.3 | element 13 |
| 24 | -1.811 | 0.019 | air |  |
| 25 | 3.683 | 0.193 | 1.84666 / 23.9 | element 14 |
| 26 | infinity | 0.231 | air |  |
| 27 | infinity | 1.412 | 1.51633 / 64.1 | prisms and glass plates as one block |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2 | magnification | position 2 | -0.013 |  | 6.5e-05 | printed | Embodiment 1, table 1, in text.md |
| f_group1 | focal length of group 1 divided by the focal length of the lens | surfaces 1 to 8 | -1.12 |  | 0.012 | printed | below table 1 in text.md |
| f_group4 | focal length of group 4 divided by the focal length of the lens | surfaces 20 to 28, position 1 | 2.45 |  | 0.02 | printed | below table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1. The spaces of position 2 are printed for a magnification
  of -0.013. The object distance there is calculated from that number.
- The table was read by an AI from the text of the patent and traced before it was taken.
