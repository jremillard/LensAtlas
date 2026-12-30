# Camera lens, 5 elements, 25 mm, f/4

- lens: US7050245B2/table-11
- source: US7050245B2
- example: Table 11, prescription 7 for figure 12 in text.md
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
| 1 | 14.878 | 1.563 | 1.517 / 64.17 | element 1 |
| 2 | infinity | 0.26 | air |  |
| 3 | 6.796 | 1.931 | 1.805 / 25.36 | element 2 |
| 4 | 3.872 | 2.902 | 1.62 / 60.32 | element 3 |
| 5 | 5.072 | 0.586 | air |  |
| 6 | infinity | 2.935 | air | stop |
| 7 | -24.452 | 1.116 | 1.487 / 70.41 | element 4 |
| 8 | 24.452 | 2.319 | air |  |
| 9 | 25.942 | 1.674 | 1.717 / 47.96 | element 5 |
| 10 | -25.942 | 9.551027 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | Table 11, prescription 7 for figure 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and field are from the text, for all prescriptions: an f/4 stop and a field of view of
  about 15 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
