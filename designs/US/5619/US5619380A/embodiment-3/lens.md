# Endoscope objective, 2 elements, 1 mm, f/8.902

- lens: US5619380A/embodiment-3
- source: US5619380A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 8.902
- half_field_deg: 47.05
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective by Olympus for the tip of an endoscope that carries a video sensor. It has only two
lens elements with the stop between the negative front lens and the positive rear group, and sees
94.1 degrees at f/8.902. All surfaces are spherical. All lengths are scaled to a focal length of 1.
The long distance to the image leaves room for a mirror or prism that turns the light by 90 degrees
to a sensor lying along the tip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7962 | 0.1179 | 1.48749 / 70.2 | element 1 |
| 2 | 0.4925 | 0.1085 | air |  |
| 3 | infinity | 0.0632 | air | stop |
| 4 | -0.9842 | 0.3758 | 1.7865 / 50 | element 2 |
| 5 | -0.4293 | 1.506034 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -1.174 | mm | 0.0047 | printed | Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 0.7459 | mm | 0.00298 | printed | Embodiment 3 in text.md |

## Printed but not compared

- The image height, the curves of the plots and the condition values. See [text.md](../text.md) and
  the PDF.

## Notes

- The patent prints an image height of 0.7727 for the edge of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
