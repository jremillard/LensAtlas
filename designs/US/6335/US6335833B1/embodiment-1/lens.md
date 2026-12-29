# Microscope zoom lens, 14 elements, 63 to 828 mm

- lens: US6335833B1/embodiment-1
- source: US6335833B1
- example: Embodiment 1
- type: microscope zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 63 to 828
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by Olympus Optical Co., Ltd. from the patent "Afocal zoom lens system for
streroscopic microscopes". It has 14 elements with spherical surfaces only. With the imaging lens of
the patent the focal length is 63 to 828 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent, from the side of the objective.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 11.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d10 | d15 |
|---|---|---|---|---|
| 1 | 63 | 1.3 | 98.453 | 2.45 |
| 2 | 216 | 26.037 | 53.319 | 22.846 |
| 3 | 828 | 38.369 | 4.083 | 59.751 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.134 | 2.78 | 1.51633 / 64.1 | element 1 |
| 2 | -82.82 | 0.3 | air |  |
| 3 | 111.588 | 3 | 1.51633 / 64.1 | element 2 |
| 4 | -53.373 | 1.9 | 1.834 / 37.2 | element 3 |
| 5 | 290.084 | d5 | air |  |
| 6 | -61.961 | 1.8 | 1.58913 / 61.2 | element 4 |
| 7 | 15.248 | 3.54 | 1.80518 / 25.4 | element 5 |
| 8 | 30.023 | 3.698 | air |  |
| 9 | -95.274 | 3.47 | 1.6779 / 55.3 | element 6 |
| 10 | 51.382 | d10 | air |  |
| 11 | 247.551 | 2.05 | 1.7552 / 27.5 | element 7 |
| 12 | 48.601 | 2.78 | 1.51633 / 64.1 | element 8 |
| 13 | -75.142 | 0.25 | air |  |
| 14 | 63.249 | 1.9 | 1.497 / 81.6 | element 9 |
| 15 | -78.439 | d15 | air |  |
| 16 | -93.353 | 1.65 | 1.60311 / 60.7 | element 10 |
| 17 | 36.086 | 1.68 | 1.7552 / 27.5 | element 11 |
| 18 | 73.754 | 5 | air |  |
| 19 | 40.647 | 3 | 1.52249 / 59.8 | element 12 |
| 20 | 190.448 | 2.097 | air |  |
| 21 | 35.524 | 3.5 | 1.48749 / 70.2 | element 13 |
| 22 | infinity | 2 | 1.57099 / 50.8 | element 14 |
| 23 | 26.819 | 27 | air |  |
| 24 | infinity | 100 | 1.51633 / 64.1 |  |
| 25 | infinity | 28.5 | air |  |
| 26 | infinity | 65 | 1.56883 / 56.3 |  |
| 27 | infinity | 19.6031 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 63 | mm | 0.63 | printed | printed magnification 0.7, times the focal length of the objective, 90.0 mm |
| f_2 | focal length | position 2 | 216 | mm | 2.16 | printed | printed magnification 2.4, times the focal length of the objective, 90.0 mm |
| f_3 | focal length | position 3 | 828 | mm | 4.5 | printed | printed magnification 9.2, times the focal length of the objective, 90.0 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the magnification with an objective of focal length 90.0 mm. The focal length of
  the zoom lens with its imaging lens is the magnification times this. The objective is not part of
  the table.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: the imaging lens has a printed numerical aperture of 0.032 on the side of the image.
