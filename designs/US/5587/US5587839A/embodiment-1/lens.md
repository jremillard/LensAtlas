# Endoscope objective, 5 elements, 1 mm

- lens: US5587839A/embodiment-1
- source: US5587839A
- example: Embodiment 1 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Objective lens system for
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0135 behind surface 4, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.216 | 1.883 / 41 | element 1 |
| 2 | 0.48 | 0.221 | air |  |
| 3 | 1.967 | 0.518 | 1.80518 / 25.4 | element 2 |
| 4 | infinity | 0.027 | air |  |
| 5 | infinity | 0.696 | 1.713 / 53.9 | element 3 |
| 6 | -0.864 | 0.054 | air |  |
| 7 | infinity | 0.572 | 1.62041 / 60.3 | element 4 |
| 8 | -0.674 | 0.216 | 1.80518 / 25.4 | element 5 |
| 9 | -1.8 | 0.404 | air |  |
| 10 | infinity | 2.54 | 1.51633 / 64.1 | glass block |
| 11 | infinity | -0.03437544 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1bf_f2 | focal length of element 1 times the paraxial focus behind surface 9 (without the glass block), divided by the squared focal length |  | 1.11 |  | 0.008 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a focal length of 1. This is not printed; the table gives 1.0009.
- The glass block at the end (surfaces 10 and 11) touches the sensor: the image falls on its last
  face within 0.04 mm.
- Stop: it stands between the second and the third lens element.
- The table was read by an AI from the text of the patent and traced before it was taken.
