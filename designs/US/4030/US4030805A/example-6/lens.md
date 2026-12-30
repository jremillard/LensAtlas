# Infrared lens for 3 to 5 um, 4 elements, 100 mm, f/0.64

- lens: US4030805A/example-6
- source: US4030805A
- example: Example 6
- type: infrared lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 0.64
- half_field_deg: 10.0
- wavelength_um: 3.8
- reading: AI

## Description

A very fast lens for heat cameras, of silicon and germanium, with a flat window in front of the
detector. It works from 3.2 to 4.8 um. All lengths are for a focal length of 100 mm and can be
scaled. From the patent "Infra-red lenses".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 3.8 um. The number behind it is the constringence that the patent gives for
  3.3 to 4.7 um.

## System

- Object at infinity.
- Stop: -70.1 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.712 | 17.401 | 3.4261 / 368 | element 1, Silicon |
| 2 | 202.38 | 58.963 | air |  |
| 3 | -418.469 | 8.701 | 4.0268 / 164 | element 2, Germanium |
| 4 | -1186.21 | 38.543 | air |  |
| 5 | 59.675 | 14.5 | 4.0268 / 164 | element 3, Germanium |
| 6 | 53.438 | 11.691 | air |  |
| 7 | 62.461 | 7.948 | 4.0268 / 164 | element 4, Germanium |
| 8 | 80.316 | 15.663 | air |  |
| 9 | infinity | 1.87 | 1.6830 / 11 | window, Sapphire |
| 10 | infinity | 1.68 | air |  |

Materials are index / constringence in the infrared.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text before the examples ("a focal length F of 100 millimetres") |
| f_element1 | focal length of element 1 |  | 155 | mm | 0.6 | printed | text after Example 6 |
| f_element2 | focal length of element 2 |  | -215 | mm | 0.6 | printed | text after Example 6 |
| f_element3 | focal length of element 3 |  | 226 | mm | 0.6 | printed | text after Example 6 |
| f_element4 | focal length of element 4 |  | 70 | mm | 0.6 | printed | text after Example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field of view of 20 degrees is taken as the full angle.
- Stop: the patent gives the place of the entrance pupil, 70.1 mm behind surface 1. It is meant in
  the space in front of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
