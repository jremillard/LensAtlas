# Camera lens, 10 elements, 1 mm, f/2

- lens: US3976365A/embodiment-3
- source: US3976365A
- example: Embodiment 3 in text.md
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
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large-aperture, ultra wide angle
photographic lens system". It has 10 elements with spherical surfaces only. The focal length is 1 mm
at f/2, with a half field of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.05205 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1566 | 0.1859 | 1.72 / 43.7 | element 1 |
| 2 | 5.5649 | 0.006 | air |  |
| 3 | 1.1925 | 0.0697 | 1.72 / 50.3 | element 2 |
| 4 | 0.5291 | 0.231 | air |  |
| 5 | 2.6413 | 0.0651 | 1.757 / 47.9 | element 3 |
| 6 | 0.6309 | 0.0976 | air |  |
| 7 | 3.945 | 0.3837 | 1.61659 / 36.6 | element 4 |
| 8 | -11.256 | 0.0046 | air |  |
| 9 | 1.0887 | 0.0651 | 1.67 / 57.3 | element 5 |
| 10 | 0.6404 | 0.4359 | 1.5934 / 34.8 | element 6 |
| 11 | -1.7832 | 0.1041 | air |  |
| 12 | -12.1151 | 0.2012 | 1.757 / 47.9 | element 7 |
| 13 | -0.8601 | 0.0697 | 1.80518 / 25.4 | element 8 |
| 14 | 1.844 | 0.1104 | air |  |
| 15 | -3.1194 | 0.1301 | 1.6968 / 55.6 | element 9 |
| 16 | -0.9239 | 0.0093 | air |  |
| 17 | 8.9834 | 0.1394 | 1.6968 / 55.6 | element 10 |
| 18 | -1.7999 | 1.7557 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.7557 | mm | 0.006 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: the space behind surface 11 is printed as 1.041 and taken as 0.1041; the
  space behind surface 14 is printed as 0.1204 and taken as 0.1104. The printed image distance and
  the focal lengths of the groups then follow.
- The field angle of 92 degrees stands in the text for all embodiments.
- Stop: the text says that it is between the thick cemented doublet (elements 5 and 6) and the
  negative cemented doublet behind it. The middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
