# Camera lens, 11 elements, 1 mm, f/2.8

- lens: US3981563A/table-3
- source: US3981563A
- example: Table 3 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Retrofocus wide angle lens
system". It has 11 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0776 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.016 | 0.185 | 1.6968 / 55.9 | element 1 |
| 2 | 8.86 | 0.0039 | air |  |
| 3 | 1.6892 | 0.0818 | 1.618 / 62.96 | element 2 |
| 4 | 0.5519 | 0.2532 | air |  |
| 5 | 1.7801 | 0.06 | 1.618 / 62.96 | element 3 |
| 6 | 0.6846 | 0.1424 | air |  |
| 7 | -10.5201 | 0.2995 | 1.7557 / 27 | element 4 |
| 8 | -3.2402 | 0.005 | air |  |
| 9 | 1.0121 | 0.0633 | 1.785 / 50.38 | element 5 |
| 10 | 0.6218 | 0.1039 | air |  |
| 11 | 0.8567 | 0.3144 | 1.7003 / 47.75 | element 6 |
| 12 | -3.0469 | 0.1143 | 1.5725 / 57.5 | element 7 |
| 13 | -2.2077 | 0.1552 | air |  |
| 14 | 19.6632 | 0.0678 | 1.80518 / 25.23 | element 8 |
| 15 | 1.2951 | 0.0569 | air |  |
| 16 | 38.5074 | 0.1261 | 1.618 / 62.96 | element 9 |
| 17 | -0.9497 | 0.0039 | air |  |
| 18 | -6.896 | 0.05 | 1.765 / 46.57 | element 10 |
| 19 | 0.9558 | 0.2027 | 1.60311 / 60.86 | element 11 |
| 20 | -1.0057 | 1.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.75 | mm | 0.011 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is behind the second lens group, in front of the lens with
  surface r13.
- The thickness after surface r17 is printed as 0.0050. The printed sum of all thicknesses and
  spaces (2.2892) agrees only with 0.0500.
- Radius r16 is printed as +0.9497. Used: -0.9497. The aberration table of the patent (Petzval term
  0.4021 of surface 16) gives it, and with it the focal length and the back focus are the printed
  ones.
- The table was read by an AI from the text of the patent and traced before it was taken.
