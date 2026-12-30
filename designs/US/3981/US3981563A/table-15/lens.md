# Camera lens, 10 elements, 1 mm, f/2.8

- lens: US3981563A/table-15
- source: US3981563A
- example: Table 15 in text.md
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
| 1 | 2.5466 | 0.185 | 1.72 / 57.47 | element 1 |
| 2 | 7.1111 | 0.0039 | air |  |
| 3 | 2.0412 | 0.0976 | 1.6388 / 59.96 | element 2 |
| 4 | 0.5863 | 0.2844 | air |  |
| 5 | 1.9356 | 0.06 | 1.60311 / 60.86 | element 3 |
| 6 | 0.8368 | 0.1088 | air |  |
| 7 | 9.3429 | 0.2311 | 1.68893 / 31.01 | element 4 |
| 8 | -7.6425 | 0.005 | air |  |
| 9 | 1.1508 | 0.0633 | 1.7495 / 50.41 | element 5 |
| 10 | 0.5752 | 0.1137 | air |  |
| 11 | 0.8428 | 0.3904 | 1.66998 / 39.2 | element 6 |
| 12 | -2.4971 | 0.1465 | air |  |
| 13 | 7.0175 | 0.1692 | 1.62004 / 36.3 | element 7 |
| 14 | -1.0407 | 0.0678 | 1.80518 / 25.23 | element 8 |
| 15 | 1.6 | 0.0569 | air |  |
| 16 | -6.0765 | 0.1397 | 1.62135 / 61.34 | element 9 |
| 17 | -0.7255 | 0.0039 | air |  |
| 18 | -6.1929 | 0.0884 | 1.6388 / 59.96 | element 10 |
| 19 | -1.4001 | 1.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 15 in text.md |
| bf | paraxial focus from the last surface |  | 1.75 | mm | 0.011 | printed | Table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is behind the second lens group, in front of the lens with
  surface r13.
- Three numbers behind surfaces r11, r12 and r13 are printed ten times too small: 0.0390, 0.0146 and
  0.0169. Used: 0.3904, 0.1465 and 0.1692. The last two are the values of the sister example, table
  17, and the printed sum of all thicknesses and spaces (2.2156) agrees only with these.
- The space after surface r16 is printed as 0.0390. Used: 0.0039, as in all other examples; the
  printed sum agrees.
- Radius r12 is printed as +2.4971. The aberration table of the patent (Petzval term 0.1606 of
  surface 12) needs -2.4971. With these numbers the focal length and the back focus are the printed
  ones.
- The table was read by an AI from the text of the patent and traced before it was taken.
