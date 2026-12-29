# Camera lens, 6 elements, 100 mm, f/2.9

- lens: US6519097B2/embodiment-2
- source: US6519097B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 23.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Gaussian lens for photography". It
has 6 elements with spherical surfaces only. The focal length is 100 mm at f/2.9, with a half field
of 23.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.2484 | 5.852 | 1.78589 / 44.2 | element 1 |
| 2 | 112.3889 | 1.2179 | air |  |
| 3 | 37.1741 | 7.4327 | 1.5168 / 64.1 | element 2 |
| 4 | 191.3033 | 0.1317 | air |  |
| 5 | 160.1187 | 2.5675 | 1.59318 / 38.7 | element 3 |
| 6 | 24.4616 | 14.6299 | air |  |
| 7 | infinity | 12.1915 | air | stop |
| 8 | -26.7739 | 3.2259 | 1.70988 / 29.5 | element 4 |
| 9 | -420.2059 | 0.1761 | air |  |
| 10 | -291.515 | 9.1437 | 1.7725 / 49.6 | element 5 |
| 11 | -38.6085 | 0.2438 | air |  |
| 12 | -379.4235 | 8.7779 | 1.78589 / 44.2 | element 6 |
| 13 | -59.1449 | 76.077087 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 76.077 | mm | 0.304 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
