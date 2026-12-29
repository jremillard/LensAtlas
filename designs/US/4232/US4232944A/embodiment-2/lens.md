# Camera lens, 6 elements, 1 mm

- lens: US4232944A/embodiment-2
- source: US4232944A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Standard photographic lens". It has 6
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1176 behind surface 5, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.579 | 0.0654 | 1.72 / 46.03 | element 1 |
| 2 | 1.399 | 0.0018 | air |  |
| 3 | 0.438 | 0.0827 | 1.72 / 46.03 | element 2 |
| 4 | 1.182 | 0.0845 | 1.72022 / 29.31 | element 3 |
| 5 | 0.278 | 0.2352 | air |  |
| 6 | -0.274 | 0.0494 | 1.68893 / 31.08 | element 4 |
| 7 | infinity | 0.0756 | 1.72 / 46.03 | element 5 |
| 8 | -0.381 | 0.0018 | air |  |
| 9 | 3.499 | 0.0545 | 1.697 / 48.51 | element 6 |
| 10 | -0.74 | 0.696106 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.694 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the cemented component or the lenses of the front half. The
  middle of the space is taken.
- Aperture: the text speaks of F/1.8 to F/2 for lenses of this kind in general.
