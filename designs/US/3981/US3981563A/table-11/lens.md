# Camera lens, 11 elements, 1 mm, f/2.8

- lens: US3981563A/table-11
- source: US3981563A
- example: Table 11 in text.md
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
- Stop: 0.0662 behind surface 14, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9788 | 0.185 | 1.6968 / 55.8 | element 1 |
| 2 | 9.6126 | 0.0039 | air |  |
| 3 | 1.7523 | 0.0818 | 1.618 / 63 | element 2 |
| 4 | 0.5683 | 0.2531 | air |  |
| 5 | 2.3818 | 0.06 | 1.63854 / 55.7 | element 3 |
| 6 | 0.7262 | 0.1404 | air |  |
| 7 | -325.4129 | 0.2378 | 1.76182 / 26.3 | element 4 |
| 8 | -4.9327 | 0.005 | air |  |
| 9 | 0.9649 | 0.0633 | 1.7745 / 50.6 | element 5 |
| 10 | 0.6444 | 0.1039 | air |  |
| 11 | 0.8746 | 0.2905 | 1.70154 / 41.1 | element 6 |
| 12 | -41.6475 | 0.02 | air |  |
| 13 | 3.0291 | 0.0969 | 1.56873 / 63.2 | element 7 |
| 14 | -8.2265 | 0.1324 | air |  |
| 15 | 2.676 | 0.0662 | 1.80518 / 25.2 | element 8 |
| 16 | 1.206 | 0.0807 | air |  |
| 17 | -9.2062 | 0.05 | 1.8075 / 35.4 | element 9 |
| 18 | 0.9022 | 0.2 | 1.60311 / 60.9 | element 10 |
| 19 | -1.0544 | 0.0039 | air |  |
| 20 | -5.5427 | 0.13 | 1.618 / 63 | element 11 |
| 21 | -0.9747 | 1.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 11 in text.md |
| bf | paraxial focus from the last surface |  | 1.75 | mm | 0.011 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is behind the second lens group, in front of the lens with
  surface r13.
- The thickness after surface r11'' is missing in the description. The claim has 0.0969.
- The table was read by an AI from the text of the patent and traced before it was taken.
