# Endoscope objective, 3 elements, 1 mm, f/3.978

- lens: US5619380A/embodiment-13
- source: US5619380A
- example: Embodiment 13, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.978
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective by Olympus for the tip of an endoscope that carries a video sensor. It has only
three lens elements, the last two cemented, with the stop between the negative front lens and the
positive rear group, and sees 130 degrees at f/3.978. All surfaces are spherical. All lengths are
scaled to a focal length of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2093 | 1.7725 / 49.66 | element 1 |
| 2 | 2.0904 | 0.0613 | air |  |
| 3 | infinity | 0.0386 | air | stop |
| 4 | -4.9556 | 0.0952 | 1.80518 / 25.43 | element 2 |
| 5 | 0.848 | 0.4808 | 1.816 / 46.62 | element 3 |
| 6 | -0.6447 | 1.204556 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 13 in text.md |

## Printed but not compared

- The image height, the curves of the plots and the condition values. See [text.md](../text.md) and
  the PDF.

## Notes

- The patent prints an image height of 0.9862 for the edge of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
