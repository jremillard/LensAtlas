# Endoscope objective, 3 elements, 1.246 mm, f/5.15

- lens: US6256155B1/embodiment-12
- source: US6256155B1
- example: Embodiment 12 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.246
- f_number: 5.15
- half_field_deg: 49.95
- magnification: -0.1126
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for endoscopes by Olympus Optical Co., Ltd. from the patent "Objective optical system".
It has 3 elements with spherical surfaces only and a block of glass, which stands for the prism that
turns the direction of view. The focal length is 1.246 mm at f/5.15, with a half field of 49.95
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.95 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.883 / 40.76 | element 1 |
| 2 | 1.5501 | 0.6505 | air |  |
| 3 | infinity | 4.488 | 1.883 / 40.76 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | infinity | 0.6311 | 1.51633 / 64.14 | element 2 |
| 7 | -1.9922 | 0.5026 | air |  |
| 8 | 14.5808 | 0.5623 | 1.51633 / 64.14 | element 3 |
| 9 | -3.205 | 0.1 | air |  |
| 10 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 11 | infinity | 0.03 | air |  |
| 12 | infinity | 1 | 1.494 / 75 |  |
| 13 | infinity | 1.7914 | air |  |
| 14 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.0610045 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.246 | mm | 0.00498 | printed | Embodiment 12 in text.md |
| ih | image height of the chief ray, magnitude | 49.95 deg | 1 | mm | 0.02 | printed | table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance, 10 mm, is printed. The magnification and the last thickness are calculated
  from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
