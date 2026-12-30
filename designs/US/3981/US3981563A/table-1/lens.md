# Camera lens, 11 elements, 1 mm, f/2.8

- lens: US3981563A/table-1
- source: US3981563A
- example: Table 1 in text.md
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
| 1 | 2.9788 | 0.185 | 1.6968 / 55.5 | element 1 |
| 2 | 9.151 | 0.0039 | air |  |
| 3 | 1.6948 | 0.0818 | 1.618 / 63.4 | element 2 |
| 4 | 0.5521 | 0.2531 | air |  |
| 5 | 1.8573 | 0.06 | 1.618 / 63.4 | element 3 |
| 6 | 0.6791 | 0.14 | air |  |
| 7 | 18.8399 | 0.3053 | 1.7557 / 27.2 | element 4 |
| 8 | -4.6715 | 0.005 | air |  |
| 9 | 1.0595 | 0.0633 | 1.785 / 49.9 | element 5 |
| 10 | 0.6401 | 0.1039 | air |  |
| 11 | 0.8793 | 0.3134 | 1.7003 / 47.7 | element 6 |
| 12 | -3.0738 | 0.1143 | 1.5725 / 57.5 | element 7 |
| 13 | -2.2163 | 0.1552 | air |  |
| 14 | 30.7729 | 0.0678 | 1.80518 / 25.4 | element 8 |
| 15 | 1.2956 | 0.0569 | air |  |
| 16 | 32.9072 | 0.1171 | 1.618 / 63.4 | element 9 |
| 17 | -0.9373 | 0.0039 | air |  |
| 18 | -6.8533 | 0.05 | 1.765 / 46.3 | element 10 |
| 19 | 1.0961 | 0.2027 | 1.60311 / 60.7 | element 11 |
| 20 | -1.0057 | 1.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.75 | mm | 0.011 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is behind the second lens group, in front of the lens with
  surface r13.
- Radius r8 is -4.6715 in the description and +4.6715 in the claim. The negative one gives the
  printed focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
