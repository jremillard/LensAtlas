# Endoscope objective, 2 elements, 0.581 mm, f/4.27

- lens: US6256155B1/embodiment-29
- source: US6256155B1
- example: Embodiment 29 in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.581
- f_number: 4.27
- half_field_deg: 60.2
- magnification: -0.05369
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for endoscopes by Olympus Optical Co., Ltd. from the patent "Objective optical system".
It has 2 elements with spherical surfaces only and a block of glass, which stands for the prism that
turns the direction of view. The focal length is 0.581 mm at f/4.27, with a half field of 60.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.2 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 0.9188 | 0.7 | air |  |
| 3 | infinity | 4.841 | 1.883 / 40.76 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | infinity | 0.05 | air | stop |
| 6 | 1.4439 | 0.5733 | 1.883 / 40.76 | element 2 |
| 7 | infinity | 0.1 | air |  |
| 8 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 9 | infinity | 0.03 | air |  |
| 10 | infinity | 0.4 | 1.514 / 75 |  |
| 11 | infinity | 0.9752 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.0501678 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.581 | mm | 0.00232 | printed | Embodiment 29 in text.md |
| ih | image height of the chief ray, magnitude | 60.2 deg | 0.5 | mm | 0.012 | printed | table of Embodiment 29 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance, 10 mm, is printed. The magnification and the last thickness are calculated
  from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
