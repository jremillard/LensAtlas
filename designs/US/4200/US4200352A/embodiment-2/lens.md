# Reproduction lens, 11 elements, 1 mm

- lens: US4200352A/embodiment-2
- source: US4200352A
- example: Embodiment 2 in text.md
- type: reproduction lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Lens system for micro film". It
has 11 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.6. The patent prints the
  numerical aperture 0.3.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.8952 | 0.2598 | 1.49593 / 69.8 | element 1 |
| 2 | -5.9913 | 0.9724 | air |  |
| 3 | 1.7523 | 0.2485 | 1.65306 / 60.2 | element 2 |
| 4 | -12.1051 | 0.0027 | air |  |
| 5 | 0.923 | 0.2224 | 1.75176 / 51.3 | element 3 |
| 6 | 1.5059 | 0.0741 | air |  |
| 7 | -89.4819 | 0.1188 | 1.52619 / 64 | element 4 |
| 8 | 0.4651 | 0.2901 | air |  |
| 9 | -0.4534 | 0.0927 | 1.80878 / 47.4 | element 5 |
| 10 | 5.2371 | 0.2969 | 1.65306 / 60.2 | element 6 |
| 11 | -0.766 | 0.0038 | air |  |
| 12 | 3.0174 | 0.0741 | 1.69992 / 32.1 | element 7 |
| 13 | 0.9575 | 0.2969 | 1.65306 / 60.2 | element 8 |
| 14 | -1.1374 | 0.0038 | air |  |
| 15 | 1.7454 | 0.1558 | 1.65306 / 60.2 | element 9 |
| 16 | infinity | 0.0253 | air |  |
| 17 | 0.8624 | 0.1853 | 1.75376 / 29.2 | element 10 |
| 18 | 0.5138 | 0.424 | 1.65306 / 60.2 | element 11 |
| 19 | 1.1629 | 0.2768165 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first lens, which the patent counts as r_0 and r_0', stands in front of the lens of embodiment
  1. Surface k of the patent is surface k + 2 here.
- The table was read by an AI from the text of the patent and traced before it was taken.
