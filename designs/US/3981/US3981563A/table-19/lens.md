# Camera lens, 10 elements, 1 mm, f/2.8

- lens: US3981563A/table-19
- source: US3981563A
- example: Table 19 in text.md
- type: camera lens
- elements: 10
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
system". It has 10 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.07325 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5521 | 0.185 | 1.72 / 52.47 | element 1 |
| 2 | 6.8978 | 0.0039 | air |  |
| 3 | 2.045 | 0.0976 | 1.6388 / 59.96 | element 2 |
| 4 | 0.583 | 0.2844 | air |  |
| 5 | 1.8932 | 0.06 | 1.60311 / 60.86 | element 3 |
| 6 | 0.8414 | 0.1088 | air |  |
| 7 | 69.3067 | 0.2318 | 1.68893 / 31.01 | element 4 |
| 8 | -5.9101 | 0.005 | air |  |
| 9 | 1.1174 | 0.0633 | 1.7495 / 50.41 | element 5 |
| 10 | 0.5685 | 0.1137 | air |  |
| 11 | 0.8083 | 0.3906 | 1.66998 / 39.2 | element 6 |
| 12 | -2.404 | 0.1465 | air |  |
| 13 | 5.9476 | 0.1692 | 1.62004 / 36.3 | element 7 |
| 14 | -0.6384 | 0.0678 | 1.80518 / 25.23 | element 8 |
| 15 | 1.6605 | 0.0569 | air |  |
| 16 | -6.4209 | 0.1396 | 1.62135 / 61.34 | element 9 |
| 17 | -0.6749 | 0.0039 | air |  |
| 18 | -5.0481 | 0.1027 | 1.6388 / 59.96 | element 10 |
| 19 | -1.4297 | 1.76 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 19 in text.md |
| bf | paraxial focus from the last surface |  | 1.76 | mm | 0.011 | printed | Table 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is behind the second lens group, in front of the lens with
  surface r13.
- The thickness after surface r11 is printed as 0.0391. The printed sum of all thicknesses and
  spaces (2.2307) agrees only with 0.3906.
- Radius r11 is 0.8083 in the description and 0.8033 in the claim. The aberration table of the
  patent (Petzval term 0.4963 of surface 11) gives 0.8083.
- The table was read by an AI from the text of the patent and traced before it was taken.
