# Microscope zoom lens, 14 elements, 63 to 828 mm

- lens: US6335833B1/embodiment-6
- source: US6335833B1
- example: Embodiment 6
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
| 1 | 63 | 1.449 | 98.526 | 2.455 |
| 2 | 216 | 25.994 | 53.696 | 22.739 |
| 3 | 828 | 38.389 | 4.122 | 59.917 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.775 | 2.77 | 1.497 / 81.6 | element 1 |
| 2 | -113.831 | 0.3 | air |  |
| 3 | 151.399 | 3 | 1.56883 / 56.3 | element 2 |
| 4 | -57.905 | 1.87 | 1.801 / 35 | element 3 |
| 5 | 784.659 | d5 | air |  |
| 6 | -70.517 | 1.78 | 1.6393 / 44.9 | element 4 |
| 7 | 14.179 | 3.6 | 1.80518 / 25.4 | element 5 |
| 8 | 46.389 | 4.4411 | air |  |
| 9 | -83.725 | 2.26 | 1.6779 / 55.3 | element 6 |
| 10 | 34.852 | d10 | air |  |
| 11 | 495.28 | 1.94 | 1.72342 / 38 | element 7 |
| 12 | 27.061 | 2.66 | 1.56883 / 56.3 | element 8 |
| 13 | -130.922 | 0.25 | air |  |
| 14 | 48.114 | 2 | 1.48749 / 70.2 | element 9 |
| 15 | -54.903 | d15 | air |  |
| 16 | -97.008 | 1.7 | 1.70154 / 41.2 | element 10 |
| 17 | 31.924 | 2 | 1.7847 / 26.3 | element 11 |
| 18 | 101.307 | 5 | air |  |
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
