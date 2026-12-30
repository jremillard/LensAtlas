# Camera lens, 4 elements, 35 mm, f/2.8

- lens: US4749263A/objective-lens
- source: US4749263A
- example: the objective lens of Tables 1 and 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Rear conversion lens system". It
has 4 elements with spherical surfaces only. The focal length is 35 mm at f/2.8, with a half field
of 31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.751 | 3.826 | 1.7885 / 45.7 | element 1 |
| 2 | 34.311 | 0.9 | air |  |
| 3 | -58.87 | 2.247 | 1.6727 / 32.2 | element 2 |
| 4 | 11.206 | 1.078 | air |  |
| 5 | 56.3 | 1.061 | 1.65446 / 33.7 | element 3 |
| 6 | 10.264 | 4.162 | 1.805 / 41 | element 4 |
| 7 | -28.811 | 1.2 | air |  |
| 8 | infinity | 26.60499 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | the objective lens of Tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The camera lens in front of the converters. The text gives 35 mm and f/2.8.
- The image distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
