# Eyepiece, 3 elements, 7.35 mm

- lens: US5059004A/embodiment-1
- source: US5059004A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.35
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Fuji Photo Optical Co., Ltd. from the patent "Eyepiece system". It has 3 elements
with spherical surfaces only. The focal length is 7.35 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.615.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.621 | 5.5 | 1.55919 / 53.9 | element 1 |
| 2 | -6.25 | 1 | 1.80518 / 25.4 | element 2 |
| 3 | -20.492 | 4.76 | air |  |
| 4 | 4.302 | 3 | 1.7725 / 49.6 | element 3 |
| 5 | 18.762 | 1.4913 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.35 | mm | 0.0294 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05059004-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Aperture: the plots of the patent are labelled with a numerical aperture of 0.45.
