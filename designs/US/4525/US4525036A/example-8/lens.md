# Zoom lens, 15 elements, 1 to 5.953 mm, f/1

- lens: US4525036A/example-8
- source: US4525036A
- example: Example 8 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.953
- f_number: 1
- half_field_deg: 25.95 to 4.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Tokyo Shibaura Denki Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 1 to 5.953 mm at f/1, with a half field of 25.95
to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 25.95 | 0.129 | 4.122 | 0.426 | 0.1095394 |
| 2 | 2.849 | 1 | not given | 2.808 | 1.054 | 0.815 | 0.1095489 |
| 3 | 5.953 | 1 | 4.7 | 3.952 | 0.355 | 0.37 | 0.1081624 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.398 | 0.32 | 1.80518 / 25.4 | element 1 |
| 2 | 5.779 | 1.21 | 1.51633 / 64.1 | element 2 |
| 3 | -20.034 | 0.02 | air |  |
| 4 | 5.485 | 0.74 | 1.60311 / 60.7 | element 3 |
| 5 | 34.404 | d5 | air |  |
| 6 | 25.396 | 0.15 | 1.7725 / 49.6 | element 4 |
| 7 | 2.226 | 0.53 | air |  |
| 8 | -2.763 | 0.13 | 1.6968 / 55.5 | element 5 |
| 9 | 2.763 | 0.39 | 1.84666 / 23.9 | element 6 |
| 10 | -51.376 | d10 | air |  |
| 11 | -3.216 | 0.13 | 1.6968 / 55.5 | element 7 |
| 12 | -26.708 | d12 | air |  |
| 13 | infinity | 0.16 | air | stop |
| 14 | 15.459 | 0.61 | 1.6968 / 55.5 | element 8 |
| 15 | -3.25 | 0.13 | air |  |
| 16 | 3.705 | 0.51 | 1.713 / 53.8 | element 9 |
| 17 | -31.693 | 0.31 | air |  |
| 18 | -3.1 | 0.17 | 1.80518 / 25.4 | element 10 |
| 19 | -24.3 | 0.02 | air |  |
| 20 | 2.272 | 0.58 | 1.6968 / 55.5 | element 11 |
| 21 | 12.203 | 0.58 | air |  |
| 22 | 3.329 | 0.12 | 1.80518 / 25.4 | element 12 |
| 23 | 1.428 | 0.32 | air |  |
| 24 | 6.285 | 0.43 | 1.60311 / 60.7 | element 13 |
| 25 | -3.365 | 0.02 | air |  |
| 26 | 1.849 | 0.3 | 1.51633 / 64.1 | element 14 |
| 27 | 5.576 | 0.9 | air |  |
| 28 | infinity | 0.67 | 1.51633 / 64.1 | element 15 |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 2.849 | mm | 0.0114 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 5.953 | mm | 0.0238 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed back focus is 0.102; the table gives 0.108 to 0.110 at all positions. Rounded numbers
  can make this difference.
- The radius of surface 11 is printed as 3.216 without its minus sign. With -3.216 all focal lengths
  follow and the image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
