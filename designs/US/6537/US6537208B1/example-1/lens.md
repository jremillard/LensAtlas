# Magnifying endoscope objective with moving image sensor, example 1

- lens: US6537208B1/example-1
- source: US6537208B1
- example: Example 1 in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.038
- f_number: 9.631
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical imaging system with
movable solid-state imaging device for focus control". It has 8 elements with spherical surfaces
only. The focal length is 1.038 mm at f/9.631. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d13 | d17 |
|---|---|---|---|---|---|
| 1 | 1.038 | 13 | 9.631 | 0.0057 | -0.003074967 |
| 2 | 1.038 | 0.814 | not given | 0.9768 | 0.001188684 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1534 | 1.57135 / 52.95 | element 1 |
| 2 | 0.3693 | 0.1678 | air |  |
| 3 | 1.3513 | 0.4111 | 1.80518 / 25.42 | element 2 |
| 4 | infinity | 0.0163 | air |  |
| 5 | infinity | 0.5081 | 1.48749 / 70.23 | element 3 |
| 6 | -0.5552 | 0.1217 | air |  |
| 7 | infinity | 0.5332 | 1.53996 / 59.46 | element 4 |
| 8 | -0.5801 | 0.1775 | 1.80518 / 25.42 | element 5 |
| 9 | -1.498 | 1.0311 | air |  |
| 10 | infinity | 0 | air |  |
| 11 | 3.3494 | 0.4558 | 1.883 / 40.76 | element 6 |
| 12 | infinity | 0.02 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0.3 | 1.51633 / 64.14 | element 7 |
| 15 | infinity | 0.25 | 1.51633 / 64.14 | element 8 |
| 16 | infinity | 0.0021 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.038 | mm | 0.00415 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 1.038 | mm | 0.00415 | printed | Example 1 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.02 | printed | the table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Scaled so that the image height is 1 mm. Position 1 is the far object, position 2 the near one;
  the image sensor moves.
- The aperture stop is not marked in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
