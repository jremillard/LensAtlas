# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4095873A/example-6
- source: US4095873A
- example: Example 6 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Miniature and large aperture
retrofocus wide-angle photographic lens". It has 10 elements with spherical surfaces only. The focal
length is 100 mm at f/1.4, with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 6.796 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 349.515 | 33.883 | 1.62041 / 60.3 | element 1 |
| 2 | 1019.316 | 0.485 | air |  |
| 3 | 134.82 | 5.825 | 1.618 / 63.4 | element 2 |
| 4 | 76 | 36.65 | air |  |
| 5 | 122.578 | 5.825 | 1.618 / 63.4 | element 3 |
| 6 | 77.949 | 15.631 | air |  |
| 7 | 160.757 | 5.874 | 1.618 / 63.4 | element 4 |
| 8 | 79.284 | 19.417 | air |  |
| 9 | infinity | 7.282 | 1.51633 / 64.1 | filter |
| 10 | infinity | 2.427 | air | filter |
| 11 | 351.942 | 89.223 | 1.80518 / 25.4 | element 5 |
| 12 | -589.338 | 13.592 | air |  |
| 13 | 613.859 | 56.699 | 1.717 / 47.9 | element 6 |
| 14 | -152.055 | 0.388 | air |  |
| 15 | -465.534 | 5.825 | 1.84666 / 23.9 | element 7 |
| 16 | 198.267 | 15.243 | air |  |
| 17 | infinity | 5.825 | 1.84666 / 23.9 | element 8 |
| 18 | 387.102 | 31.893 | 1.618 / 63.4 | element 9 |
| 19 | -162.626 | 0.485 | air |  |
| 20 | 291.748 | 29.612 | 1.757 / 47.9 | element 10 |
| 21 | -447.53 | 180.966 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 180.966 | mm | 0.1 | printed | Example 6 in text.md |
| f_a | focal length of groups A and B | surfaces 1 to 8 | -108.554 | mm | 0.4 | printed | text.md, below the table: F_A.B |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the C group and the D group; its exact place in this space is not
  printed.
- The lens is scaled to a focal length of 100 mm.
- The thicknesses d13, d15 and d18 are missing in the text. d13 = 5.825 follows from the printed
  distance d_C.D = 165.727. For d15 and d18 the values of the nearly equal lens of example 3 are
  used (5.825 and 29.612); with them the focal length and the image distance come out as printed
  (100.01 and 180.97).
- The table was read by an AI from the text of the patent and traced before it was taken.
