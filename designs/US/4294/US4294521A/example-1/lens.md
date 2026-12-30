# Zoom lens, 8 elements, 1 to 1.41073 mm

- lens: US4294521A/example-1
- source: US4294521A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.41073
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Rear stop type zoom lens". It has 8
elements with spherical surfaces only. The focal length is 1 to 1.41073 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 16, at the distance s16 in the table, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | s16 | d16 |
|---|---|---|---|---|
| 1 | 1 | 0.650564 | 0.026232 | 0.972184 |
| 2 | 1.41073 | 0.026232 | 0.202282 | 1.148903 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.36654 | 0.041972 | 1.6481 / 33.8 | element 1 |
| 2 | 1.576775 | 0.106333 | air |  |
| 3 | -6.201956 | 0.036725 | 1.51633 / 64 | element 2 |
| 4 | 2.10043 | 0.084162 | air |  |
| 5 | 3.036415 | 0.081811 | 1.80518 / 25.5 | element 3 |
| 6 | -7.125202 | d6 | air |  |
| 7 | 0.645669 | 0.097621 | 1.62041 / 60.3 | element 4 |
| 8 | 2.247986 | 0.005246 | air |  |
| 9 | 0.558079 | 0.089936 | 1.62041 / 60.3 | element 5 |
| 10 | 1.842916 | 0.005246 | air |  |
| 11 | 0.46429 | 0.059361 | 1.6968 / 55.6 | element 6 |
| 12 | 0.689567 | 0.043619 | air |  |
| 13 | 22.459594 | 0.037903 | 1.80518 / 25.5 | element 7 |
| 14 | 0.364344 | 0.052031 | air |  |
| 15 | -7.104266 | 0.041437 | 1.80518 / 25.5 | element 8 |
| 16 | -0.967889 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.41073 | mm | 0.00564 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.97235 | mm | 0.00389 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.1484 | mm | 0.00459 | printed | lens table of Example 1 in text.md |
| f_front | focal length of the front group | surfaces 1 to 6 | -2.23279 | mm | 0.0179 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Printed radius of surface 12: 1.689567. Used: 0.689567. With the printed number the focal length
  is 0.585. With the changed one both printed focal lengths and both printed image distances come
  out within 0.1 %, and no other change of one digit, sign or power of ten does that.
- The focal length of the front group is printed without its minus sign (2.23279).
- Stop: the iris stands still behind the lens, and both groups move. Its distance from surface 16 is
  printed for the two ends of the zoom range.
- Aperture: the text only says that a lens of 37 to 55 mm for a camera with 35 mm film can be built
  from these examples with f/3.8.
