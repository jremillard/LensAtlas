# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4377326A/embodiment-3
- source: US4377326A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Macro lens system". It has 6 elements
with spherical surfaces only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.019 | 7.108 | 1.72916 / 54.68 | element 1 |
| 2 | 419.364 | 0.395 | air |  |
| 3 | 31.332 | 9.25 | 1.617 / 62.79 | element 2 |
| 4 | 362.464 | 3.011 | 1.7495 / 35.27 | element 3 |
| 5 | 23.368 | 20.277 | air |  |
| 6 | -22.266 | 3.017 | 1.804 / 46.57 | element 4 |
| 7 | -8503.992 | 9.279 | 1.617 / 62.79 | element 5 |
| 8 | -33.338 | 0.5 | air |  |
| 9 | -550.872 | 6.884 | 1.755 / 52.33 | element 6 |
| 10 | -56.032 | 45.599593 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- The range of magnification of 1.7 to 8 for the lenses of this invention.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the text gives F/2.8 for the lenses of this invention, not for this table alone.
