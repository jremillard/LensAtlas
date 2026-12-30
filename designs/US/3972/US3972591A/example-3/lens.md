# Zoom lens, 20 elements, 7.239 to 68.83 mm, f/1.4

- lens: US3972591A/example-3
- source: US3972591A
- example: Example 3 in text.md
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

| position | focal length | half field (deg) | d6 | d11 | d17 | d36 |
|---|---|---|---|---|---|---|
| 1 | 7.239 | 27.1 | 1.179 | 68.564 | 2.121 | 9.306885 |
| 2 | 15.72 | not given | 15.005 | 47.551 | 9.308 | 9.306837 |
| 3 | 68.83 | 2.9 | 28.831 | 12.458 | 30.575 | 9.306786 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.29 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 54.169 | 0.78 | air |  |
| 3 | 55.638 | 9 | 1.64 / 60.2 | element 2 |
| 4 | -169.83 | 0.2 | air |  |
| 5 | 43.387 | 6 | 1.64 / 60.2 | element 3 |
| 6 | 164.541 | d6 | air |  |
| 7 | 414.98 | 1 | 1.713 / 54 | element 4 |
| 8 | 18.635 | 5.2 | air |  |
| 9 | -31.727 | 0.7 | 1.6968 / 55.7 | element 5 |
| 10 | 19.199 | 3.5 | 1.80518 / 25.4 | element 6 |
| 11 | 102.561 | d11 | air |  |
| 12 | 200.58 | 1.5 | 1.80518 / 25.4 | element 7 |
| 13 | 42.381 | 0.99 | air |  |
| 14 | 46.967 | 6.5 | 1.64 / 60.2 | element 8 |
| 15 | -38.752 | 0.2 | air |  |
| 16 | 36.555 | 3 | 1.6516 / 58.6 | element 9 |
| 17 | 108.907 | d17 | air |  |
| 18 | -73.881 | 0.7 | 1.6516 / 58.6 | element 10 |
| 19 | 22.26 | 2.3 | 1.80518 / 25.4 | element 11 |
| 20 | 44.8785 | 2.35 | air |  |
| 21 | infinity | 11 | 1.63854 / 55.4 | element 12 |
| 22 | infinity | 6 | air |  |
| 23 | 21.144 | 2.45 | 1.762 / 40.2 | element 13 |
| 24 | 71.845 | 1.4 | air |  |
| 25 | 11.782 | 3.62 | 1.713 / 54 | element 14 |
| 26 | 32.121 | 1.42 | 1.80518 / 25.4 | element 15 |
| 27 | 8.3216 | 6.18 | air |  |
| 28 | -13.972 | 1 | 1.7847 / 26.2 | element 16 |
| 29 | 53.881 | 4.66 | 1.6779 / 53.3 | element 17 |
| 30 | -18.843 | 0.5 | air |  |
| 31 | 133.88 | 1.84 | 1.66446 / 35.8 | element 18 |
| 32 | -31.226 | 0.1 | air |  |
| 33 | 22.425 | 1.89 | 1.589 / 48.6 | element 19 |
| 34 | 315.807 | 1.2 | air |  |
| 35 | infinity | 6.8 | 1.63854 / 55.4 | element 20 |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.239 | mm | 0.029 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 15.72 | mm | 0.0629 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 68.83 | mm | 0.275 | printed | Example 3 in text.md |
| f_a | focal length of group 1 | surfaces 1 to 6 | 61.14 | mm | 0.05 | printed | Example 3 in text.md |
| f_b | focal length of group 2 | surfaces 7 to 11 | -15.119 | mm | 0.05 | printed | Example 3 in text.md |
| f_c | focal length of group 3 | surfaces 12 to 17 | 35.714 | mm | 0.05 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A radius printed as 0. is a flat surface.
- The two thick plates of glass 1.63854 are prisms (for the finder and for splitting the light),
  given as glass blocks.
- The table was read by an AI from the text of the patent and traced before it was taken.
