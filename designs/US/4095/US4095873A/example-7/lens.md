# Camera lens, 9 elements, 100 mm, f/1.4

- lens: US4095873A/example-7
- source: US4095873A
- example: Example 7 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Miniature and large aperture
retrofocus wide-angle photographic lens". It has 9 elements with spherical surfaces only. The focal
length is 100 mm at f/1.4, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 6.796 behind surface 12, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 408.859 | 35.151 | 1.618 / 63.4 | element 1 |
| 2 | 1326.694 | 0.485 | air |  |
| 3 | 142.718 | 5.828 | 1.618 / 63.4 | element 2 |
| 4 | 78.421 | 32.426 | air |  |
| 5 | 128.29 | 5.865 | 1.618 / 63.4 | element 3 |
| 6 | 81.441 | 18.98 | air |  |
| 7 | 161.794 | 5.842 | 1.618 / 63.4 | element 4 |
| 8 | 78.193 | 22.788 | air |  |
| 9 | infinity | 7.282 | 1.51633 / 64.1 | filter |
| 10 | infinity | 0.485 | air | filter |
| 11 | 325.243 | 88.18 | 1.80518 / 25.4 | element 5 |
| 12 | -381.074 | 13.592 | air |  |
| 13 | 807.84 | 60.41 | 1.72916 / 54.7 | element 6 |
| 14 | -156.014 | 0.388 | air |  |
| 15 | -497.315 | 7.661 | 1.92286 / 20.9 | element 7 |
| 16 | 194.265 | 15.638 | air |  |
| 17 | -4152.361 | 34.213 | 1.72916 / 54.7 | element 8 |
| 18 | -187.957 | 0.485 | air |  |
| 19 | 336.916 | 22.55 | 1.72916 / 54.7 | element 9 |
| 20 | -403.796 | 179.427 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 179.427 | mm | 0.1 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the C group and the D group; its exact place in this space is not
  printed.
- The lens is scaled to a focal length of 100 mm.
- The thickness d13 is missing in the text. d13 = 7.661 follows from the printed distance d_C.D =
  170.231; with it the focal length and the image distance come out as printed (100.00 and 179.43).
- F_A.B is printed as "170.231" in the description, which is the value of d_C.D. The claim has
  -106.564.
- The table was read by an AI from the text of the patent and traced before it was taken.
