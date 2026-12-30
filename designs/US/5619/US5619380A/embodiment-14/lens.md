# Endoscope objective, 3 elements, 1 mm, f/4.456

- lens: US5619380A/embodiment-14
- source: US5619380A
- example: Embodiment 14, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.456
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective by Olympus for the tip of an endoscope that carries a video sensor. It has only
three lens elements, the last two cemented, with the stop between the negative front lens and the
positive rear group, and sees 110 degrees at f/4.456. All surfaces are spherical. All lengths are
scaled to a focal length of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1856 | 1.72916 / 54.68 | element 1 |
| 2 | 1.4756 | 0.0341 | air |  |
| 3 | infinity | 0.0878 | air | stop |
| 4 | -5.6354 | 0.0845 | 1.80518 / 25.43 | element 2 |
| 5 | 0.8362 | 0.3983 | 1.816 / 46.62 | element 3 |
| 6 | -0.6145 | 1.228431 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 14 in text.md |

## Printed but not compared

- The image height, the curves of the plots and the condition values. See [text.md](../text.md) and
  the PDF.

## Notes

- The patent prints an image height of 0.8742 for the edge of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
