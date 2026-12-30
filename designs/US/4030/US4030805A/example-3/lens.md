# Infrared lens for 8 to 13 um, 4 elements, 100 mm, f/0.55

- lens: US4030805A/example-3
- source: US4030805A
- example: Example 3
- type: infrared lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 0.55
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
- Stop: 45.72 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.368 | 13.715 | 4.0028 / 1004 | element 1, Germanium |
| 2 | 181.438 | 83.107 | air |  |
| 3 | -201.977 | 7.481 | 4.0028 / 1004 | element 2, Germanium |
| 4 | -366.057 | 26.423 | air |  |
| 5 | 63.474 | 22.56 | 4.0028 / 1004 | element 3, Germanium |
| 6 | 58.048 | 6.84 | air |  |
| 7 | 62.196 | 5.837 | 4.0028 / 1004 | element 4, Germanium |
| 8 | 87.739 | 6.798 | air |  |
| 9 | infinity | 1.473 | 4.0028 / 1004 | window, Germanium |
| 10 | infinity | 1.51 | air |  |

Materials are index / constringence in the infrared.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text before the examples ("a focal length F of 100 millimetres") |
| f_element1 | focal length of element 1 |  | 149 | mm | 0.6 | printed | text after Example 3 |
| f_element2 | focal length of element 2 |  | -155 | mm | 0.6 | printed | text after Example 3 |
| f_element3 | focal length of element 3 |  | 107 | mm | 0.6 | printed | text after Example 3 |
| f_element4 | focal length of element 4 |  | 61 | mm | 0.6 | printed | text after Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field of view of 20 degrees is taken as the full angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
