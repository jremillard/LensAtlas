# Zoom projection lens, 18 elements, 0.7 to 0.96 mm, f/2.7 to 3.3

- lens: US6542310B2/embodiment-2
- source: US6542310B2
- example: Table 3, Embodiment 2 in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 0.7 to 0.96
- f_number: 2.7 to 3.3
- half_field_deg: 30.2 to 22.9
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide converter lens". It has
18 elements with spherical surfaces only. The focal length is 0.7 to 0.96 mm at f/2.7 to 3.3, with a
half field of 30.2 to 22.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: not given. Use surface 21. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d16 | d20 | d23 | d25 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.7 | 2.7 | 30.2 | 0.491 | 1.14 | 0.292 | 0.277 | 0.3092269 |
| 2 | 0.96 | 3.3 | 22.9 | 0.249 | 0.755 | 0.726 | 0.47 | 0.3053253 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.081 | 0.25 | 1.52033 / 58.6 | element 1 |
| 2 | 19.789 | 0.031 | air |  |
| 3 | 3.417 | 0.156 | 1.80811 / 46.3 | element 2 |
| 4 | 1.202 | 0.438 | air |  |
| 5 | -7.628 | 0.125 | 1.81078 / 40.7 | element 3 |
| 6 | 1.581 | 0.234 | 1.85504 / 23.6 | element 4 |
| 7 | 10.496 | 0.5 | air |  |
| 8 | 1.648 | 0.302 | 1.48915 / 70.1 | element 5 |
| 9 | -2.753 | 0.156 | 1.85504 / 23.6 | element 6 |
| 10 | -4.91 | 0.031 | air |  |
| 11 | 3.881 | 0.203 | 1.51872 / 64 | element 7 |
| 12 | -3.881 | 0.046 | air |  |
| 13 | 6.608 | 0.062 | 1.51872 / 64 | element 8 |
| 14 | 0.96 | 0.256 | air |  |
| 15 | -1.249 | 0.053 | 1.51872 / 64 | element 9 |
| 16 | 1.538 | d16 | air |  |
| 17 | infinity | 0.138 | 1.77621 / 49.3 | element 10 |
| 18 | -1.791 | 0.006 | air |  |
| 19 | 1.514 | 0.103 | 1.70557 / 41 | element 11 |
| 20 | 2.633 | d20 | air |  |
| 21 | 3.952 | 0.041 | 1.69417 / 30.8 | element 12 |
| 22 | 0.928 | 0.127 | 1.77621 / 49.3 | element 13 |
| 23 | -3.463 | d23 | air |  |
| 24 | 1.295 | 0.044 | 1.81264 / 25.2 | element 14 |
| 25 | 0.863 | d25 | air |  |
| 26 | -0.535 | 0.059 | 1.85504 / 23.6 | element 15 |
| 27 | -1.359 | 0.197 | 1.71615 / 53.6 | element 16 |
| 28 | -0.705 | 0.006 | air |  |
| 29 | 9.248 | 0.177 | 1.71615 / 53.6 | element 17 |
| 30 | -1.753 | 0.314 | air |  |
| 31 | 2.803 | 0.132 | 1.81264 / 25.2 | element 18 |
| 32 | -22.951 | 0 | air |  |
| 33 | infinity | 0.719 | 1.51825 / 63.8 | plane plate |
| 34 | infinity | 0.084 | air |  |
| 35 | infinity | 0.094 | 1.51825 / 63.8 | plane plate |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.7 | mm | 0.013 | printed | Table 3, Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 0.96 | mm | 0.013 | printed | Table 3, Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A wide converter (surfaces 1 to 10) in front of a projection lens. The patent prints the lens from
  the screen side: the object is the screen.
- Stop: the text says that the diaphragm is between the eleventh and the twelfth element. It does
  not print its place.
- The printed focal lengths are rounded. The image stays in place within 0.004 mm at both ends.
- The table was read by an AI from the text of the patent and traced before it was taken.
