# Camera lens, 10 elements, 1 mm, f/2

- lens: US3976365A/embodiment-1
- source: US3976365A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large-aperture, ultra wide angle
photographic lens system". It has 10 elements with spherical surfaces only. The focal length is 1 mm
at f/2, with a half field of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.0822 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3797 | 0.1858 | 1.72 / 43.7 | element 1 |
| 2 | 6.0515 | 0.006 | air |  |
| 3 | 1.0602 | 0.0697 | 1.72 / 50.3 | element 2 |
| 4 | 0.538 | 0.2313 | air |  |
| 5 | 2.5597 | 0.065 | 1.757 / 47.9 | element 3 |
| 6 | 0.642 | 0.0975 | air |  |
| 7 | 3.7555 | 0.47 | 1.61659 / 36.6 | element 4 |
| 8 | 80.9316 | 0.0046 | air |  |
| 9 | 1.1565 | 0.065 | 1.67 / 57.3 | element 5 |
| 10 | 0.676 | 0.3864 | 1.5934 / 34.8 | element 6 |
| 11 | -2.0937 | 0.1644 | air |  |
| 12 | -18.7474 | 0.176 | 1.757 / 47.9 | element 7 |
| 13 | -0.9208 | 0.0697 | 1.80518 / 25.4 | element 8 |
| 14 | 2.0162 | 0.1092 | air |  |
| 15 | -3.0293 | 0.1301 | 1.6968 / 55.6 | element 9 |
| 16 | -0.9252 | 0.0046 | air |  |
| 17 | 4.4424 | 0.1393 | 1.6968 / 55.6 | element 10 |
| 18 | -2.2486 | 1.75229 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.7522 | mm | 0.00701 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of about 92 degrees for the lenses of this invention, not for
  this table alone.
- Stop: the text says that it is behind the thick cemented component. The middle of the space is
  taken.
