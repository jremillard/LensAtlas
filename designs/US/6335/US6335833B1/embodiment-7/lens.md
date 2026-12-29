# Microscope zoom lens, 14 elements, 63 to 828 mm

- lens: US6335833B1/embodiment-7
- source: US6335833B1
- example: Embodiment 7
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
| 1 | 63 | 1.3 | 98.43 | 2.45 |
| 2 | 216 | 26.023 | 53.33 | 22.828 |
| 3 | 828 | 38.341 | 4.157 | 59.682 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.353 | 2.86 | 1.51633 / 64.1 | element 1 |
| 2 | -102.622 | 0.3 | air |  |
| 3 | 115.903 | 2.96 | 1.497 / 81.6 | element 2 |
| 4 | -61.889 | 1.91 | 1.834 / 37.2 | element 3 |
| 5 | 425.779 | d5 | air |  |
| 6 | -75.253 | 1.69 | 1.6779 / 55.3 | element 4 |
| 7 | 14.571 | 3.54 | 1.80518 / 25.4 | element 5 |
| 8 | 34.593 | 4.2544 | air |  |
| 9 | -165.633 | 1.77 | 1.741 / 52.7 | element 6 |
| 10 | 52.037 | d10 | air |  |
| 11 | 161.506 | 1.98 | 1.80518 / 25.4 | element 7 |
| 12 | 52.287 | 2.68 | 1.497 / 81.6 | element 8 |
| 13 | -79.619 | 0.385 | air |  |
| 14 | 66.8 | 2.93 | 1.51633 / 64.1 | element 9 |
| 15 | -82.125 | d15 | air |  |
| 16 | -100.561 | 1.76 | 1.6516 / 58.5 | element 10 |
| 17 | 41.701 | 1.8 | 1.80518 / 25.4 | element 11 |
| 18 | 82.069 | 5 | air |  |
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
