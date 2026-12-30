# Endoscope objective, 3 elements, 1 mm, f/3.927

- lens: US5619380A/embodiment-12
- source: US5619380A
- example: Embodiment 12, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.927
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective by Olympus for the tip of an endoscope that carries a video sensor. It has only
three lens elements, the last two cemented, with the stop between the negative front lens and the
positive rear group, and sees 140 degrees at f/3.927. All surfaces are spherical. All lengths are
scaled to a focal length of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2151 | 1.51633 / 64.15 | element 1 |
| 2 | 2.0588 | 0.1499 | air |  |
| 3 | infinity | 0.0396 | air | stop |
| 4 | -3.4926 | 0.0978 | 1.80518 / 25.43 | element 2 |
| 5 | 0.7762 | 0.4941 | 1.816 / 46.62 | element 3 |
| 6 | -0.665 | 1.203877 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 12 in text.md |

## Printed but not compared

- The image height, the curves of the plots and the condition values. See [text.md](../text.md) and
  the PDF.

## Notes

- The patent prints an image height of 1.0139 for the edge of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
