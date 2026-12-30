# Camera lens, 11 elements, 1 mm, f/2.8

- lens: US3981563A/table-5
- source: US3981563A
- example: Table 5 in text.md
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
| 1 | 2.9883 | 0.185 | 1.6968 / 55.9 | element 1 |
| 2 | 9.3516 | 0.0039 | air |  |
| 3 | 1.714 | 0.0818 | 1.618 / 62.96 | element 2 |
| 4 | 0.5467 | 0.2532 | air |  |
| 5 | 1.8936 | 0.06 | 1.618 / 62.96 | element 3 |
| 6 | 0.6699 | 0.14 | air |  |
| 7 | 23.0909 | 0.3051 | 1.7557 / 27 | element 4 |
| 8 | -5.3541 | 0.005 | air |  |
| 9 | 1.076 | 0.0633 | 1.785 / 50.38 | element 5 |
| 10 | 0.6336 | 0.1039 | air |  |
| 11 | 0.8961 | 0.3138 | 1.7003 / 47.75 | element 6 |
| 12 | -2.8234 | 0.1143 | 1.5725 / 57.5 | element 7 |
| 13 | -2.3429 | 0.1552 | air |  |
| 14 | 1.9367 | 0.0722 | 1.92286 / 20.49 | element 8 |
| 15 | 1.1427 | 0.0569 | air |  |
| 16 | -7.8761 | 0.1185 | 1.618 / 62.96 | element 9 |
| 17 | -0.8624 | 0.0039 | air |  |
| 18 | -5.8494 | 0.05 | 1.765 / 46.57 | element 10 |
| 19 | 0.8038 | 0.2535 | 1.60311 / 60.86 | element 11 |
| 20 | -1.1525 | 1.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 5 in text.md |
| bf | paraxial focus from the last surface |  | 1.75 | mm | 0.011 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is behind the second lens group, in front of the lens with
  surface r13.
- The thickness after surface r17 is printed as 0.0050. The printed sum of all thicknesses and
  spaces (2.3395) agrees only with 0.0500.
- Radius r18 is printed as +1.1525 in the description and -1.1525 in the claim. The negative one
  gives the printed focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
