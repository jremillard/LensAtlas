# Camera lens, 11 elements, 1 mm, f/2.8

- lens: US3981563A/table-9
- source: US3981563A
- example: Table 9 in text.md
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
- Stop: 0.07675 behind surface 14, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0097 | 0.185 | 1.6968 / 55.8 | element 1 |
| 2 | 9.5238 | 0.0039 | air |  |
| 3 | 1.7392 | 0.0818 | 1.618 / 62.96 | element 2 |
| 4 | 0.5583 | 0.2531 | air |  |
| 5 | 1.7119 | 0.06 | 1.61762 / 52.7 | element 3 |
| 6 | 0.634 | 0.1404 | air |  |
| 7 | 12.2941 | 0.2032 | 1.76182 / 26.28 | element 4 |
| 8 | -5.2168 | 0.005 | air |  |
| 9 | 1.1673 | 0.0633 | 1.7745 / 50.64 | element 5 |
| 10 | 0.6587 | 0.1039 | air |  |
| 11 | 0.899 | 0.2999 | 1.70154 / 41.05 | element 6 |
| 12 | -29.7442 | 0.02 | air |  |
| 13 | 4.6607 | 0.1064 | 1.5725 / 57.5 | element 7 |
| 14 | -2.5614 | 0.1535 | air |  |
| 15 | 7.1921 | 0.0678 | 1.80518 / 25.23 | element 8 |
| 16 | 1.1202 | 0.0807 | air |  |
| 17 | 92.2509 | 0.1231 | 1.618 / 62.96 | element 9 |
| 18 | -0.8883 | 0.0039 | air |  |
| 19 | -4.7371 | 0.05 | 1.7995 / 42.47 | element 10 |
| 20 | 1.7013 | 0.2 | 1.60311 / 60.86 | element 11 |
| 21 | -0.9916 | 1.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 9 in text.md |
| bf | paraxial focus from the last surface |  | 1.75 | mm | 0.011 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is behind the second lens group, in front of the lens with
  surface r13.
- The thickness after surface r17 is printed as 0.0050. The printed sum of all thicknesses and
  spaces (2.2050) agrees only with 0.0500.
- The table was read by an AI from the text of the patent and traced before it was taken.
