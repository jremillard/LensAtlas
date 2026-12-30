# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4101204A/embodiment-4
- source: US4101204A
- example: Embodiment 4 in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Medium
magnification objective for video disks". It has 4 elements with spherical surfaces only. The focal
length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.9. The patent prints the
  numerical aperture 0.45.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.9317 | 0.532 | 1.7497 / 27.5 | element 1 |
| 2 | -0.8683 | 0.265 | air |  |
| 3 | -16.8908 | 0.466 | 1.6327 / 35.4 | element 2 |
| 4 | -1.9384 | 0.394 | air |  |
| 5 | 2.9783 | 0.355 | 1.6166 / 36.3 | element 3 |
| 6 | -4.1192 | 0.221 | air |  |
| 7 | 1.0517 | 0.395 | 1.7231 / 28.5 | element 4 |
| 8 | 0.7352 | 0.2326742 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1.7561 / 26.6 for the first and the last glass. With them the printed focal
  lengths do not follow (first lens 3.659 for 3.704, last lens -6.984 for -7.09, whole lens 0.992
  for 1). With 1.7497 / 27.5 and 1.7231 / 28.5, the glasses of the same two lenses in embodiment 3,
  they are 3.704, -7.094 and 1.000.
- The table was read by an AI from the text of the patent and traced before it was taken.
