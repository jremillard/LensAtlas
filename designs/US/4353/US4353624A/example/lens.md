# Relay lens, 6 elements

- lens: US4353624A/example
- source: US4353624A
- example: The example of the patent
- type: microscope relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Olympus Optical Co., Ltd. from the patent "Afocal relay lens system". It has 6
elements with spherical surfaces only. It is afocal: parallel light enters and parallel light
leaves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 1 mm for drawings.
- Field: not given.
- Image plane: none, the light leaves parallel. The last thickness is chosen freely.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.329 | 1.5 | 1.6425 / 58.37 | element 1 |
| 2 | 16.617 | 3 | 1.497 / 81.6 | element 2 |
| 3 | 240.41 | 10 | air |  |
| 4 | 695.54 | 2 | 1.56138 / 45.18 | element 3 |
| 5 | 48.835 | 6 | 1.48749 / 70.15 | element 4 |
| 6 | -27.401 | 0.5 | air |  |
| 7 | 25.499 | 6.5 | 1.5119 / 58.14 | element 5 |
| 8 | -53.219 | 10.5 | air |  |
| 9 | -24.213 | 2.5 | 1.56013 / 46.99 | element 6 |
| 10 | 33.222 | 10 | air | to a free distance |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification of the image: diameter of the leaving beam divided by that of the entering beam |  | 0.998 |  | 0.00399 | printed | text next to the table |
| fg1 | focal length of the lens group of surfaces 1 to 3 |  | -31.6 | mm | 0.253 | printed | text or table |
| fg2 | focal length of the lens group of surfaces 4 to 8 |  | 22.2 | mm | 0.178 | printed | text or table |
| fg3 | focal length of the lens group of surfaces 9 to 10 |  | -24.6 | mm | 0.197 | printed | text or table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Field: the plots of the patent are labelled up to an image height of 10.48. The lens is afocal
  here, so this is not the height at its image.
