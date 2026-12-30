# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4472034A/embodiment-3
- source: US4472034A
- example: Embodiment 3 in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.78
- reading: AI

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Optical read-out
lens system for optically recorded disks". It has 4 elements with spherical surfaces only. The focal
length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.78 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.9081 | 0.3334 | 1.74404 / 26.52 | element 1 |
| 2 | -1.7769 | 0.0222 | air |  |
| 3 | infinity | 0.3578 | 1.74404 / 26.52 | element 2 |
| 4 | -2.1088 | 0.0222 | air |  |
| 5 | 2.1088 | 0.3578 | 1.74404 / 26.52 | element 3 |
| 6 | infinity | 0.0222 | air |  |
| 7 | 1.089 | 0.3399 | 1.76587 / 25.68 | element 4 |
| 8 | 2.0876 | 0.8561471 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 1 is -0.9081, the patent
  text has -0.0981. With this number the printed focal length and the focal length of the first lens
  follow.
- For infinite distance on the side of surface 1, as in the other examples. The printed working
  distance of 0.856 counts to the disc, which is a cover glass of 0.2778 (index 1.4886). The printed
  numerical aperture is 0.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
