# Endoscope objective, 5 elements, 1 mm

- lens: US5208702A/embodiment-9
- source: US5208702A
- example: Embodiment 9 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 60 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.252 | 1.883 / 40.78 | element 1 |
| 2 | 0.5638 | 0.6719 | air |  |
| 3 | 6.9994 | 0.6887 | 1.7725 / 49.66 | element 2 |
| 4 | -1.0963 | 0.0672 | air |  |
| 5 | infinity | 0.5599 | air | stop |
| 6 | infinity | 0.8399 | 1.52 / 74 |  |
| 7 | infinity | 0.4087 | air |  |
| 8 | 2.7391 | 0.7839 | 1.58913 / 60.97 | element 3 |
| 9 | -1.1131 | 0.2016 | 1.84666 / 23.78 | element 4 |
| 10 | -6.1484 | 0.4815 | air |  |
| 11 | 2.78 | 0.4479 | 1.7725 / 49.66 | element 5 |
| 12 | infinity | 1.047 | 1.54814 / 45.78 |  |
| 13 | infinity | 0.224 | 1.52287 / 59.89 |  |
| 14 | infinity | -0.0905844 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 9 in text.md |
| ih | image height of the chief ray, magnitude | 60 deg | 0.9239 | mm | 0.0185 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints NA = 0.0118, the numerical aperture at the object, but no object distance, so no
  F-number follows from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
