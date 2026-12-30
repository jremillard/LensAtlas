# Camera lens, 11 elements, 100 mm, f/1.4

- lens: US4095873A/example-4
- source: US4095873A
- example: Example 4 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 47.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Miniature and large aperture
retrofocus wide-angle photographic lens". It has 11 elements with spherical surfaces only. The focal
length is 100 mm at f/1.4, with a half field of 47.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 6.796 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 427.02 | 34.858 | 1.618 / 63.4 | element 1 |
| 2 | 1503.451 | 0.485 | air |  |
| 3 | 139.474 | 7.069 | 1.62041 / 60.3 | element 2 |
| 4 | 77.004 | 29.367 | air |  |
| 5 | 129.595 | 5.908 | 1.618 / 63.4 | element 3 |
| 6 | 81.507 | 15.705 | air |  |
| 7 | 148.761 | 5.37 | 1.62041 / 60.3 | element 4 |
| 8 | 75.801 | 23.062 | air |  |
| 9 | infinity | 7.282 | 1.51633 / 64.1 | filter |
| 10 | infinity | 1.876 | air | filter |
| 11 | 357.74 | 10.712 | 1.6935 / 53.3 | element 5 |
| 12 | 382.976 | 79.048 | 1.80518 / 25.4 | element 6 |
| 13 | -713.896 | 13.592 | air |  |
| 14 | 628.8 | 56.899 | 1.72 / 50.2 | element 7 |
| 15 | -160.17 | 0.388 | air |  |
| 16 | -723.035 | 5.819 | 1.84666 / 23.9 | element 8 |
| 17 | 189.463 | 16.275 | air |  |
| 18 | 1358.156 | 47.573 | 1.757 / 47.9 | element 9 |
| 19 | -197.235 | 0.485 | air |  |
| 20 | 285.591 | 5.81 | 1.84666 / 23.9 | element 10 |
| 21 | 180.289 | 33.113 | 1.618 / 60.3 | element 11 |
| 22 | -450.043 | 178.65 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 178.65 | mm | 0.1 | printed | Example 4 in text.md |
| f_a | focal length of groups A and B | surfaces 1 to 8 | -106.564 | mm | 0.4 | printed | text.md, below the table: F_A.B |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the C group and the D group; its exact place in this space is not
  printed.
- The lens is scaled to a focal length of 100 mm.
- The thicknesses d14 and d18 are missing in the text. d14 = 5.819 follows from the printed distance
  d_C.D = 166.458. d18 = 5.81 was calculated so that the focal length and the image distance come
  out as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
