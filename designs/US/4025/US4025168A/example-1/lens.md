# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4025168A/example-1
- source: US4025168A
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle photographic lens".
It has 10 elements with spherical surfaces only. The focal length is 100 mm at f/1.4, with a half
field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 5.263 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 282.699 | 18.662 | 1.618 / 63.4 | element 1 |
| 2 | 1656.318 | 0.351 | air |  |
| 3 | 132.638 | 4.216 | 1.51633 / 64.1 | element 2 |
| 4 | 58.362 | 28.285 | air |  |
| 5 | 223.254 | 4.239 | 1.51823 / 59 | element 3 |
| 6 | 71 | 24.767 | air |  |
| 7 | infinity | 5.263 | 1.51633 / 64.1 | element 4 |
| 8 | infinity | 0.702 | air |  |
| 9 | 126.145 | 44.704 | 1.80518 / 25.4 | element 5 |
| 10 | -5909.84 | 10.526 | air |  |
| 11 | 449.925 | 30.414 | 1.7859 / 44.1 | element 6 |
| 12 | -96.757 | 5.649 | 1.84666 / 23.9 | element 7 |
| 13 | 155.464 | 16.408 | air |  |
| 14 | -367.339 | 30.418 | 1.816 / 46.8 | element 8 |
| 15 | -103.609 | 0.565 | air |  |
| 16 | 263.621 | 4.211 | 1.84666 / 23.9 | element 9 |
| 17 | 158.143 | 18.993 | 1.7725 / 49.7 | element 10 |
| 18 | -394.87 | 133.512 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 133.512 | mm | 0.3 | printed | Example 1 in text.md |
| f_a | focal length of groups 1 to 3 | surfaces 1 to 8 | -124.223 | mm | 0.3 | printed | Example 1 in text.md |
| f_b | focal length of groups 1 to 5 | surfaces 1 to 13 | -201.857 | mm | 0.8 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness after surface r1 is missing in the text. 18.662 follows from the printed sum of all
  thicknesses (248.373); then the focal length, the image distance and the partial focal lengths are
  the printed ones.
- Surfaces 7 and 8 are the filter.
- Stop: the text says that the diaphragm is between the fourth and the fifth lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
