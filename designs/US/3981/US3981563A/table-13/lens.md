# Camera lens, 10 elements, 1 mm, f/2.8

- lens: US3981563A/table-13
- source: US3981563A
- example: Table 13 in text.md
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
| 1 | 2.5552 | 0.185 | 1.72 / 52.5 | element 1 |
| 2 | 6.838 | 0.0039 | air |  |
| 3 | 2.0441 | 0.0976 | 1.6388 / 60 | element 2 |
| 4 | 0.5834 | 0.2844 | air |  |
| 5 | 1.8802 | 0.06 | 1.60311 / 60.9 | element 3 |
| 6 | 0.8445 | 0.1088 | air |  |
| 7 | 55.6902 | 0.2317 | 1.68893 / 31 | element 4 |
| 8 | -5.8786 | 0.005 | air |  |
| 9 | 1.1095 | 0.0633 | 1.7495 / 50.4 | element 5 |
| 10 | 0.567 | 0.1137 | air |  |
| 11 | 0.8306 | 0.3912 | 1.66998 / 39.2 | element 6 |
| 12 | -2.5099 | 0.1465 | air |  |
| 13 | 6.6187 | 0.1692 | 1.62004 / 36.3 | element 7 |
| 14 | -1.0407 | 0.0678 | 1.80518 / 25.2 | element 8 |
| 15 | 1.5955 | 0.0569 | air |  |
| 16 | -5.6633 | 0.125 | 1.62135 / 61.3 | element 9 |
| 17 | -0.7285 | 0.0039 | air |  |
| 18 | -5.4685 | 0.0846 | 1.6388 / 60 | element 10 |
| 19 | -1.3381 | 1.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 13 in text.md |
| bf | paraxial focus from the last surface |  | 1.75 | mm | 0.011 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is behind the second lens group, in front of the lens with
  surface r13.
- Radius r10 is missing in the description. The claim has 0.5670.
- The table was read by an AI from the text of the patent and traced before it was taken.
