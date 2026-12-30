# Camera lens, 6 elements, 0.81 mm, f/4

- lens: US6870692B2/example-2
- source: US6870692B2
- example: Example 2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.81
- f_number: 4
- half_field_deg: 45.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Wide angle lens system". It has 6 elements
with spherical surfaces only. The focal length is 0.81 mm at f/4, with a half field of 45.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3, on a glass face.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 0.621 | 2.6 | 1.5927 / 35.31 | element 2 |
| 3 | infinity | 0.6 | 1.5927 / 35.31 | element 3 |
| 4 | 1.0536 | 1 | 1.883 / 40.76 | element 4 |
| 5 | -0.8864 | 0.3 | 1.5927 / 35.31 | element 5 |
| 6 | 0.9461 | 2.7055 | 1.883 / 40.76 | element 6 |
| 7 | infinity | -0.0001043626 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.81 | mm | 0.00324 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sensor is cemented to the last glass; the picture lies on the last face.
- The table was read by an AI from the text of the patent and traced before it was taken.
