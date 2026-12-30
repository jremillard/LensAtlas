# Camera lens, 11 elements, 100 mm, f/1.4

- lens: US4095873A/example-3
- source: US4095873A
- example: Example 3 in text.md
- type: camera lens
- elements: 11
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
retrofocus wide-angle photographic lens". It has 11 elements with spherical surfaces only. The focal
length is 100 mm at f/1.4, with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 6.796 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 349.515 | 33.883 | 1.618 / 63.4 | element 1 |
| 2 | 1026.524 | 0.485 | air |  |
| 3 | 134.82 | 5.825 | 1.618 / 63.4 | element 2 |
| 4 | 76.01 | 36.65 | air |  |
| 5 | 122.5 | 5.825 | 1.618 / 63.4 | element 3 |
| 6 | 77.874 | 15.631 | air |  |
| 7 | 160.796 | 5.874 | 1.618 / 63.4 | element 4 |
| 8 | 79.277 | 19.417 | air |  |
| 9 | infinity | 7.282 | 1.51633 / 64.1 | filter |
| 10 | infinity | 2.427 | air | filter |
| 11 | 358.447 | 10.874 | 1.6968 / 55.5 | element 5 |
| 12 | 277.141 | 78.35 | 1.80518 / 25.4 | element 6 |
| 13 | -611.117 | 13.592 | air |  |
| 14 | 614.078 | 56.699 | 1.72 / 50.2 | element 7 |
| 15 | -152.981 | 0.388 | air |  |
| 16 | -465.534 | 5.825 | 1.84666 / 23.9 | element 8 |
| 17 | 198.544 | 15.243 | air |  |
| 18 | infinity | 5.825 | 1.84666 / 23.9 | element 9 |
| 19 | 386.976 | 31.893 | 1.618 / 63.4 | element 10 |
| 20 | -162.636 | 0.485 | air |  |
| 21 | 291.641 | 29.612 | 1.757 / 47.9 | element 11 |
| 22 | -449.447 | 181.155 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 181.155 | mm | 0.1 | printed | Example 3 in text.md |
| f_a | focal length of groups A and B | surfaces 1 to 8 | -108.554 | mm | 0.4 | printed | text.md, below the table: F_A.B |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the C group and the D group; its exact place in this space is not
  printed.
- The lens is scaled to a focal length of 100 mm.
- The thicknesses d14 and d16 are missing in the text. d14 = 5.825 follows from the printed distance
  d_C.D = 165.728; for d16 the same value is used, with which the focal length and the image
  distance agree (99.97 and 181.11, printed 181.155).
- The table was read by an AI from the text of the patent and traced before it was taken.
