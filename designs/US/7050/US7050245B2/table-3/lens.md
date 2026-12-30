# Camera lens, 5 elements, 25 mm, f/4

- lens: US7050245B2/table-3
- source: US7050245B2
- example: Table 3, prescription 1 for figure 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 4
- half_field_deg: 7.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Pinotage L.L.C. from the patent "Lens assembly and optical imaging using same". It
has 5 elements with spherical surfaces only. The focal length is 25 mm at f/4, with a half field of
7.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.399 | 1.563 | 1.487 / 84.47 | element 1 |
| 2 | 95.674 | 0.26 | air |  |
| 3 | 6.926 | 1.931 | 1.805 / 25.36 | element 2 |
| 4 | 4.107 | 2.902 | 1.62 / 60.32 | element 3 |
| 5 | 4.777 | 0.586 | air |  |
| 6 | infinity | 2.935 | air | stop |
| 7 | -6.393 | 1.116 | 1.717 / 47.96 | element 4 |
| 8 | -8.404 | 2.319 | air |  |
| 9 | 38.523 | 1.674 | 1.744 / 44.72 | element 5 |
| 10 | -38.523 | 9.493282 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | Table 3, prescription 1 for figure 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and field are from the text, for all prescriptions: an f/4 stop and a field of view of
  about 15 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
