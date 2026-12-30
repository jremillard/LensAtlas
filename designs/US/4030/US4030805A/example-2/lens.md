# Infrared lens for 8 to 13 um, 4 elements, 100 mm, f/0.58

- lens: US4030805A/example-2
- source: US4030805A
- example: Example 2
- type: infrared lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 0.58
- half_field_deg: 10.0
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
- Stop: 45.65 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.68 | 13.769 | 4.0028 / 1004 | element 1, Germanium |
| 2 | 181.91 | 83.008 | air |  |
| 3 | -205.82 | 7.511 | 4.0028 / 1004 | element 2, Germanium |
| 4 | -366.73 | 26.374 | air |  |
| 5 | 63.791 | 22.532 | 4.0028 / 1004 | element 3, Germanium |
| 6 | 58.087 | 6.844 | air |  |
| 7 | 62.493 | 5.86 | 4.0028 / 1004 | element 4, Germanium |
| 8 | 88.197 | 8.151 | air |  |
| 9 | infinity | 1.478 | 4.0028 / 1004 | window, Germanium |
| 10 | infinity | 0.1668529 | air |  |

Materials are index / constringence in the infrared.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text before the examples ("a focal length F of 100 millimetres") |
| f_element1 | focal length of element 1 |  | 149 | mm | 0.6 | printed | text after Example 2 |
| f_element2 | focal length of element 2 |  | -162 | mm | 0.6 | printed | text after Example 2 |
| f_element3 | focal length of element 3 |  | 109 | mm | 0.6 | printed | text after Example 2 |
| f_element4 | focal length of element 4 |  | 61 | mm | 0.6 | printed | text after Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field of view of 20 degrees is taken as the full angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
