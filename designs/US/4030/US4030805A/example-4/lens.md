# Infrared lens for 8 to 13 um, 4 elements, 100 mm, f/0.58

- lens: US4030805A/example-4
- source: US4030805A
- example: Example 4
- type: infrared lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 0.58
- half_field_deg: 6.0
- wavelength_um: 10.6
- reading: AI

## Description

A very fast lens for heat cameras, of germanium and KRS-5, with a flat window in front of the
detector. It works from 8 to 13 um. All lengths are for a focal length of 100 mm and can be scaled.
From the patent "Infra-red lenses".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10.6 um. The number behind it is the constringence that the patent gives
  for 8.5 to 12.5 um.

## System

- Object at infinity.
- Stop: 38.9 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.985 | 13.983 | 4.0028 / 1004 | element 1, Germanium |
| 2 | 193.616 | 70.756 | air |  |
| 3 | -220.9 | 6.745 | 2.3694 / 164 | element 2, KRS-5 |
| 4 | -459.777 | 33.517 | air |  |
| 5 | 77.141 | 26.302 | 4.0028 / 1004 | element 3, Germanium |
| 6 | 64.827 | 12.669 | air |  |
| 7 | 65.393 | 6.988 | 4.0028 / 1004 | element 4, Germanium |
| 8 | 89.722 | 14.312 | air |  |
| 9 | infinity | 1.492 | 4.0028 / 1004 | window, Germanium |
| 10 | infinity | 1.075 | air |  |

Materials are index / constringence in the infrared.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text before the examples ("a focal length F of 100 millimetres") |
| f_element1 | focal length of element 1 |  | 179 | mm | 0.6 | printed | text after Example 4 |
| f_element2 | focal length of element 2 |  | -316 | mm | 0.6 | printed | text after Example 4 |
| f_element3 | focal length of element 3 |  | 225 | mm | 0.6 | printed | text after Example 4 |
| f_element4 | focal length of element 4 |  | 66 | mm | 0.6 | printed | text after Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field of view of 12 degrees is taken as the full angle.
- **Misprint corrected:** R6 is printed as 65.827. With 64.827 the focal length of the third element
  is 224.5 (printed +2.25F, 200.9 with the printed radius), the whole lens has 100.0 mm (98.4
  before), and the light on the axis meets much better.
- The table was read by an AI from the text of the patent and traced before it was taken.
