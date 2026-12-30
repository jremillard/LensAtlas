# Zoom lens, 20 elements, 7.239 to 68.83 mm, f/1.4

- lens: US3972591A/example-2
- source: US3972591A
- example: Example 2 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.239 to 68.83
- f_number: 1.4
- half_field_deg: 27.1 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Greatly variable magnification zoom lens
system of large aperture ratio". It has 20 elements with spherical surfaces only. The focal length
is 7.239 to 68.83 mm at f/1.4, with a half field of 27.1 to 2.9 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d5 | d10 | d16 | d35 |
|---|---|---|---|---|---|---|
| 1 | 7.239 | 27.1 | 1.135 | 66.848 | 2.033 | 9.304447 |
| 2 | 15.72 | not given | 14.961 | 45.835 | 9.22 | 9.304411 |
| 3 | 68.83 | 2.9 | 28.787 | 10.742 | 30.487 | 9.304321 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.17 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 49.111 | 8.7 | 1.64 / 60.2 | element 2 |
| 3 | -314.35 | 0.2 | air |  |
| 4 | 46.653 | 6 | 1.64 / 60.2 | element 3 |
| 5 | 184.659 | d5 | air |  |
| 6 | 226.12 | 1 | 1.713 / 54 | element 4 |
| 7 | 18.956 | 5.2 | air |  |
| 8 | -32.642 | 0.7 | 1.6968 / 55.7 | element 5 |
| 9 | 18.272 | 3.5 | 1.80518 / 25.4 | element 6 |
| 10 | 76.2925 | d10 | air |  |
| 11 | -155.74 | 2.56 | 1.80518 / 25.4 | element 7 |
| 12 | 58.649 | 0.28 | air |  |
| 13 | 67.677 | 7.78 | 1.64 / 60.2 | element 8 |
| 14 | -33.25 | 0.2 | air |  |
| 15 | 35.292 | 4.17 | 1.6516 / 58.6 | element 9 |
| 16 | 264.487 | d16 | air |  |
| 17 | -58.196 | 0.7 | 1.6516 / 58.6 | element 10 |
| 18 | 20.822 | 2.3 | 1.80518 / 25.4 | element 11 |
| 19 | 51.8332 | 2.35 | air |  |
| 20 | infinity | 11 | 1.63854 / 55.4 | element 12 |
| 21 | infinity | 5.5 | air |  |
| 22 | 22.253 | 3.73 | 1.744 / 44.8 | element 13 |
| 23 | 59.119 | 1.9 | air |  |
| 24 | 11.689 | 3.71 | 1.713 / 54 | element 14 |
| 25 | 33.562 | 1.84 | 1.80518 / 25.4 | element 15 |
| 26 | 8.2621 | 5.41 | air |  |
| 27 | -13.651 | 0.99 | 1.7847 / 26.2 | element 16 |
| 28 | 50.924 | 3.67 | 1.6779 / 53.3 | element 17 |
| 29 | -18.928 | 0.19 | air |  |
| 30 | 118.55 | 1.84 | 1.66446 / 35.8 | element 18 |
| 31 | -32.295 | 0.08 | air |  |
| 32 | 20.755 | 2.08 | 1.58921 / 41.1 | element 19 |
| 33 | -276.285 | 1.26 | air |  |
| 34 | infinity | 6.8 | 1.63854 / 55.4 | element 20 |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.239 | mm | 0.029 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 15.72 | mm | 0.0629 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 68.83 | mm | 0.275 | printed | Example 2 in text.md |
| f_a | focal length of group 1 | surfaces 1 to 5 | 62.64 | mm | 0.05 | printed | Example 2 in text.md |
| f_b | focal length of group 2 | surfaces 6 to 10 | -15.119 | mm | 0.05 | printed | Example 2 in text.md |
| f_c | focal length of group 3 | surfaces 11 to 16 | 35.714 | mm | 0.05 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A radius printed as 0. is a flat surface.
- The two thick plates of glass 1.63854 are prisms (for the finder and for splitting the light),
  given as glass blocks.
- The table was read by an AI from the text of the patent and traced before it was taken.
