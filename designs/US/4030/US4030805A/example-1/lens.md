# Infrared lens for 8 to 13 um, 4 elements, 100 mm, f/0.59

- lens: US4030805A/example-1
- source: US4030805A
- example: Example 1
- type: infrared lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 0.59
- half_field_deg: 8.25
- wavelength_um: 10.6
- reading: AI

## Description

A very fast lens for heat cameras, of germanium, with a flat window in front of the detector. It
works from 8 to 13 um. All lengths are for a focal length of 100 mm and can be scaled. From the
patent "Infra-red lenses".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10.6 um. The number behind it is the constringence that the patent gives
  for 8.5 to 12.5 um.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.43 | 13.717 | 4.0028 / 1004 | element 1, Germanium, stop |
| 2 | 184.8 | 86.746 | air |  |
| 3 | -198.14 | 7.482 | 4.0028 / 1004 | element 2, Germanium |
| 4 | -403.4 | 26.987 | air |  |
| 5 | 60.825 | 24.441 | 4.0028 / 1004 | element 3, Germanium |
| 6 | 59.222 | 6.844 | air |  |
| 7 | 58.297 | 3.741 | 4.0028 / 1004 | element 4, Germanium |
| 8 | 83.703 | 5.097 | air |  |
| 9 | infinity | 1.473 | 4.0028 / 1004 | window, Germanium |
| 10 | infinity | 0.1193665 | air |  |

Materials are index / constringence in the infrared.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text before the examples ("a focal length F of 100 millimetres") |
| f_element1 | focal length of element 1 |  | 147 | mm | 0.6 | printed | text after Example 1 |
| f_element2 | focal length of element 2 |  | -134 | mm | 0.6 | printed | text after Example 1 |
| f_element3 | focal length of element 3 |  | 72 | mm | 0.6 | printed | text after Example 1 |
| f_element4 | focal length of element 4 |  | 58 | mm | 0.6 | printed | text after Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field of view of 16.5 degrees is taken as the full angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
