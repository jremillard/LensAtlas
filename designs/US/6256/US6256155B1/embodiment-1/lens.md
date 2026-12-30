# Endoscope objective, 3 elements, 1.103 mm, f/4.95

- lens: US6256155B1/embodiment-1
- source: US6256155B1
- example: Embodiment 1 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.103
- f_number: 4.95
- half_field_deg: 59.85
- magnification: -0.09995
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for endoscopes by Olympus Optical Co., Ltd. from the patent "Objective optical system".
It has 3 elements with spherical surfaces only and a block of glass, which stands for the prism that
turns the direction of view. The focal length is 1.103 mm at f/4.95, with a half field of 59.85
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.85 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.883 / 40.76 | element 1 |
| 2 | 1.3595 | 0.543 | air |  |
| 3 | infinity | 4.688 | 1.883 / 40.76 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | -12.1267 | 0.4947 | 1.883 / 40.76 | element 2 |
| 7 | -2.618 | 0.1735 | air |  |
| 8 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 9 | infinity | 0.1 | air |  |
| 10 | -12.2163 | 0.5211 | 1.883 / 40.76 | element 3 |
| 11 | -3.3203 | 0.15 | air |  |
| 12 | infinity | 0.62 | 1.514 / 75 |  |
| 13 | infinity | 0.03 | air |  |
| 14 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 15 | infinity | 2.0182 | air |  |
| 16 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.0554089 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.103 | mm | 0.00441 | printed | Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 59.85 deg | 1 | mm | 0.02 | printed | table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance, 10 mm, is printed. The magnification and the last thickness are calculated
  from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
