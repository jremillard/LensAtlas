# Camera lens, 4 elements, 1.11 mm, f/4

- lens: US6870692B2/example-4
- source: US6870692B2
- example: Example 4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.11
- f_number: 4
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Wide angle lens system". It has 4 elements
with spherical surfaces only. The focal length is 1.11 mm at f/4, with a half field of 27.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 2, on a glass face.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.8862 | 3 | 1.883 / 40.76 | element 1 |
| 2 | infinity | 1 | 1.883 / 40.76 | element 2 |
| 3 | -0.5816 | 0.3 | 1.5927 / 35.31 | element 3 |
| 4 | 0.8672 | 2.4605 | 1.883 / 40.76 | element 4 |
| 5 | infinity | -0.0002451608 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.00444 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sensor is cemented to the last glass; the picture lies on the last face.
- The table was read by an AI from the text of the patent and traced before it was taken.
