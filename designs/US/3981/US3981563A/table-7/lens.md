# Camera lens, 11 elements, 1 mm, f/2.8

- lens: US3981563A/table-7
- source: US3981563A
- example: Table 7 in text.md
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
| 1 | 2.9788 | 0.185 | 1.6968 / 55.8 | element 1 |
| 2 | 9.6129 | 0.0039 | air |  |
| 3 | 1.7958 | 0.0818 | 1.618 / 63 | element 2 |
| 4 | 0.5577 | 0.2531 | air |  |
| 5 | 1.7907 | 0.06 | 1.61762 / 52.7 | element 3 |
| 6 | 0.6315 | 0.1404 | air |  |
| 7 | 19.2253 | 0.2017 | 1.76182 / 26.3 | element 4 |
| 8 | -5.3552 | 0.005 | air |  |
| 9 | 1.1379 | 0.0633 | 1.7745 / 50.6 | element 5 |
| 10 | 0.6569 | 0.1039 | air |  |
| 11 | 0.912 | 0.2986 | 1.70154 / 41.1 | element 6 |
| 12 | -12.0444 | 0.02 | air |  |
| 13 | 4.9086 | 0.1064 | 1.5725 / 57.5 | element 7 |
| 14 | -2.537 | 0.1535 | air |  |
| 15 | 7.7947 | 0.0678 | 1.80518 / 25.2 | element 8 |
| 16 | 1.2044 | 0.0807 | air |  |
| 17 | 35.2347 | 0.1194 | 1.618 / 63 | element 9 |
| 18 | -0.8918 | 0.0039 | air |  |
| 19 | -7.117 | 0.05 | 1.7995 / 42.5 | element 10 |
| 20 | 1.0228 | 0.2 | 1.60311 / 60.9 | element 11 |
| 21 | -1.0394 | 1.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 7 in text.md |
| bf | paraxial focus from the last surface |  | 1.75 | mm | 0.011 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is behind the second lens group, in front of the lens with
  surface r13.
- The table was read by an AI from the text of the patent and traced before it was taken.
