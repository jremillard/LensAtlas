# Zoom lens, 10 elements, 7.2 to 21 mm, f/2 to 2.8

- lens: US5543969A/embodiment-5
- source: US5543969A
- example: Table 9, Embodiment 5 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 21
- f_number: 2 to 2.8
- half_field_deg: 23.1 to 8.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 7.2 to 21 mm at f/2 to 2.8, with a half
field of 23.1 to 8.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 7.2 | 2 | 23.1 | 3.57 | 24.43 | 0.88 | -0.005006253 |
| 2 | 14 | 2.4 | 12 | 13.77 | 10.12 | 4.98 | 0.004893959 |
| 3 | 21 | 2.8 | 8.1 | 16.15 | 3.08 | 9.65 | -0.001941127 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.284 | 1.39 | 1.80518 / 25.4 | element 1 |
| 2 | 23.039 | 0.37 | air |  |
| 3 | 27.427 | 3.34 | 1.62374 / 47.1 | element 2 |
| 4 | -248.837 | d4 | air |  |
| 5 | 39.943 | 0.99 | 1.83481 / 42.7 | element 3 |
| 6 | 7.067 | 2.58 | air |  |
| 7 | -18.771 | 0.99 | 1.7725 / 49.6 | element 4 |
| 8 | 49.642 | 0.12 | air |  |
| 9 | 16.139 | 2.77 | 1.84666 / 23.8 | element 5 |
| 10 | -73.668 | d10 | air |  |
| 11 | -315.129 | 1.87 | 1.6968 / 55.5 | element 6 |
| 12 | -26.062 | 1.71 | air |  |
| 13 | 15.927 | 2.49 | 1.8061 / 40.9 | element 7 |
| 14 | -79.506 | 0.32 | air |  |
| 15 | -28.702 | 1.09 | 1.84666 / 23.8 | element 8 |
| 16 | 28.702 | 3.47 | air |  |
| 17 | 25.49 | 1.19 | 1.80518 / 25.4 | element 9 |
| 18 | 12.854 | 0.33 | air |  |
| 19 | 19.777 | 2.57 | 1.7725 / 49.6 | element 10 |
| 20 | -19.777 | d20 | air |  |
| 21 | infinity | 23 | 1.49782 / 66.8 | plane plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.0288 | printed | Table 9, Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | Table 9, Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | Table 9, Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the last plane surface: the patent prints an image distance of 0.00.
- The table was read by an AI from the text of the patent and traced before it was taken.
