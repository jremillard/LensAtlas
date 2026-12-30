# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4095873A/example-1
- source: US4095873A
- example: Example 1 in text.md
- type: camera lens
- elements: 10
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
retrofocus wide-angle photographic lens". It has 10 elements with spherical surfaces only. The focal
length is 100 mm at f/1.4, with a half field of 47.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 6.829 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 282.073 | 38.39 | 1.618 / 63.4 | element 1 |
| 2 | 857.893 | 0.488 | air |  |
| 3 | 141.907 | 5.878 | 1.64 / 60.2 | element 2 |
| 4 | 68.712 | 41.707 | air |  |
| 5 | 166.702 | 5.854 | 1.618 / 63.4 | element 3 |
| 6 | 67.168 | 24.878 | air |  |
| 7 | infinity | 7.317 | 1.51633 / 64.1 | filter |
| 8 | infinity | 2.537 | air | filter |
| 9 | 484.917 | 76.927 | 1.80518 / 25.4 | element 4 |
| 10 | -250.893 | 6.244 | 1.717 / 47.9 | element 5 |
| 11 | -574.546 | 13.658 | air |  |
| 12 | 551.585 | 47.659 | 1.734 / 51.5 | element 6 |
| 13 | -150.249 | 0.39 | air |  |
| 14 | -384.688 | 5.854 | 1.84666 / 23.9 | element 7 |
| 15 | 198.849 | 17.268 | air |  |
| 16 | -1536.502 | 5.854 | 1.84666 / 23.9 | element 8 |
| 17 | 400.41 | 32.78 | 1.6968 / 55.5 | element 9 |
| 18 | -157.551 | 0.488 | air |  |
| 19 | 322.741 | 26.366 | 1.7725 / 49.7 | element 10 |
| 20 | -470.98 | 179 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 179 | mm | 0.1 | printed | Example 1 in text.md |
| f_a | focal length of groups A and B | surfaces 1 to 6 | -116.836 | mm | 0.4 | printed | text.md, below the table: F_A.B |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between the C group and the D group; its exact place in this space is not
  printed.
- The lens is scaled to a focal length of 100 mm.
- The thickness d14 is missing in the description. Used: 5.854, from the claim.
- The table was read by an AI from the text of the patent and traced before it was taken.
