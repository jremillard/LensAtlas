# Endoscope objective, 5 elements, 1 mm, f/3.54

- lens: US6956703B2/embodiment-4
- source: US6956703B2
- example: Embodiment 4 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.54
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Corporation from the patent "Objective lens for endoscope". It has
5 elements with spherical surfaces only. The focal length is 1 mm at f/3.54, with a half field of 65
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3969 | 1.883 / 40.76 | element 1 |
| 2 | 0.9061 | 0.6945 | air |  |
| 3 | 2.512 | 0.9922 | 1.51633 / 64.14 | element 2 |
| 4 | 32.2766 | 0.0595 | air |  |
| 5 | infinity | 1.389 | 1.883 / 40.76 | flat face of the third element, stop, element 3 |
| 6 | -1.9069 | 0.2381 | air |  |
| 7 | 4.9854 | 1.5875 | 1.755 / 52.32 | element 4 |
| 8 | -1.4684 | 0.4961 | 1.92286 / 18.9 | element 5 |
| 9 | -5.1195 | 0.4384 | air |  |
| 10 | infinity | 0.7937 | 1.51633 / 64.14 | plate |
| 11 | infinity | 0.4978374 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| f2 | focal length of element 2 |  | 5.22 | mm | 0.01 | printed | Embodiment 4 in text.md |
| f3 | focal length of element 3 |  | 2.16 | mm | 0.005 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies on the flat front face of the third element.
- The table prints 0.5059 as the last space; light from infinity comes together at 0.4978, light
  from a near object at the printed distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
