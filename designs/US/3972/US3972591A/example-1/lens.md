# Zoom lens, 20 elements, 7.238 to 68.79 mm, f/1.4

- lens: US3972591A/example-1
- source: US3972591A
- example: Example 1 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.238 to 68.79
- f_number: 1.4
- half_field_deg: 27.1 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Greatly variable magnification zoom lens
system of large aperture ratio". It has 20 elements with spherical surfaces only. The focal length
is 7.238 to 68.79 mm at f/1.4, with a half field of 27.1 to 2.9 degrees. The table gives 3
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

| position | focal length | half field (deg) | d6 | d11 | d16 | d35 |
|---|---|---|---|---|---|---|
| 1 | 7.238 | 27.1 | 1 | 68.654 | 2.006 | 9.318555 |
| 2 | 15.72 | not given | 14.826 | 47.639 | 9.195 | 9.318549 |
| 3 | 68.79 | 2.9 | 28.652 | 12.561 | 30.446 | 9.318333 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 191.7 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 58.385 | 0.366 | air |  |
| 3 | 62.232 | 8.5 | 1.64 / 60.2 | element 2 |
| 4 | -168.79 | 0.2 | air |  |
| 5 | 43.4021 | 6.5 | 1.64 / 60.2 | element 3 |
| 6 | 207.42 | d6 | air |  |
| 7 | 267.23 | 1 | 1.713 / 54 | element 4 |
| 8 | 18.235 | 5.3 | air |  |
| 9 | -29.654 | 0.7 | 1.6968 / 55.7 | element 5 |
| 10 | 18.9525 | 4.5 | 1.80518 / 25.4 | element 6 |
| 11 | 125.36 | d11 | air |  |
| 12 | 5852.3 | 1.19 | 1.80518 / 25.4 | element 7 |
| 13 | 43.22 | 6.98 | 1.64 / 60.2 | element 8 |
| 14 | -37.9 | 0.2 | air |  |
| 15 | 38.2234 | 3.71 | 1.6516 / 58.6 | element 9 |
| 16 | 224.952 | d16 | air |  |
| 17 | -60.061 | 0.7 | 1.6516 / 58.6 | element 10 |
| 18 | 21.63 | 2.3 | 1.80518 / 25.4 | element 11 |
| 19 | 50.002 | 2.35 | air |  |
| 20 | infinity | 11 | 1.63854 / 55.4 | element 12 |
| 21 | infinity | 6.06 | air |  |
| 22 | 21.63 | 3.37 | 1.762 / 40.2 | element 13 |
| 23 | 63.98 | 2.62 | air |  |
| 24 | 12.0776 | 3.07 | 1.713 / 54 | element 14 |
| 25 | 29.918 | 1.83 | 1.80518 / 25.4 | element 15 |
| 26 | 8.5258 | 6.07 | air |  |
| 27 | -13.987 | 1 | 1.80518 / 25.4 | element 16 |
| 28 | 57.565 | 3.96 | 1.6779 / 55.3 | element 17 |
| 29 | -19.74 | 0.41 | air |  |
| 30 | 117.089 | 2.03 | 1.66446 / 35.8 | element 18 |
| 31 | -32.11 | 0.1 | air |  |
| 32 | 21.7328 | 2.13 | 1.58144 / 40.7 | element 19 |
| 33 | -132.36 | 1.2 | air |  |
| 34 | infinity | 6.8 | 1.63854 / 55.4 | element 20 |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.238 | mm | 0.029 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 15.72 | mm | 0.0629 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 68.79 | mm | 0.275 | printed | Example 1 in text.md |
| f_a | focal length of group 1 | surfaces 1 to 6 | 61.153 | mm | 0.05 | printed | Example 1 in text.md |
| f_b | focal length of group 2 | surfaces 7 to 11 | -15.12 | mm | 0.05 | printed | Example 1 in text.md |
| f_c | focal length of group 3 | surfaces 12 to 16 | 35.716 | mm | 0.05 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A radius printed as 0. is a flat surface.
- The two thick plates of glass 1.63854 are prisms (for the finder and for splitting the light),
  given as glass blocks.
- The table was read by an AI from the text of the patent and traced before it was taken.
