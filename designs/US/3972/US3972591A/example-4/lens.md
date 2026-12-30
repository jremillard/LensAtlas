# Zoom lens, 21 elements, 7.239 to 68.83 mm, f/1.4

- lens: US3972591A/example-4
- source: US3972591A
- example: Example 4 in text.md
- type: zoom lens
- elements: 21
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
system of large aperture ratio". It has 21 elements with spherical surfaces only. The focal length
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

| position | focal length | half field (deg) | d8 | d13 | d19 | d38 |
|---|---|---|---|---|---|---|
| 1 | 7.239 | 27.1 | 1.339 | 69.98 | 2.056 | 9.321984 |
| 2 | 15.72 | not given | 15.165 | 48.967 | 9.243 | 9.321916 |
| 3 | 68.83 | 2.9 | 28.991 | 13.874 | 30.51 | 9.321832 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -452.18 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 91.642 | 1.13 | air |  |
| 3 | 95.327 | 6.5 | 1.713 / 54 | element 2 |
| 4 | -169.32 | 0.2 | air |  |
| 5 | 182.65 | 4 | 1.60311 / 60.7 | element 3 |
| 6 | -230.35 | 0.2 | air |  |
| 7 | 40.571 | 5.2 | 1.60311 / 60.7 | element 4 |
| 8 | 93.8515 | d8 | air |  |
| 9 | 101.06 | 0.7 | 1.713 / 54 | element 5 |
| 10 | 20.514 | 5.5 | air |  |
| 11 | -31.549 | 0.7 | 1.6968 / 55.7 | element 6 |
| 12 | 18.838 | 3.5 | 1.80518 / 25.4 | element 7 |
| 13 | 50.9964 | d13 | air |  |
| 14 | 130.16 | 1 | 1.80518 / 25.4 | element 8 |
| 15 | 48.981 | 1.34 | air |  |
| 16 | 57.122 | 6 | 1.64 / 60.2 | element 9 |
| 17 | -40.845 | 0.2 | air |  |
| 18 | 38.987 | 2.5 | 1.6516 / 58.6 | element 10 |
| 19 | 109.837 | d19 | air |  |
| 20 | -81.113 | 0.7 | 1.6516 / 58.6 | element 11 |
| 21 | 22.079 | 2.3 | 1.80518 / 25.4 | element 12 |
| 22 | 42.8213 | 2.35 | air |  |
| 23 | infinity | 11 | 1.63854 / 55.4 | element 13 |
| 24 | infinity | 5.5 | air |  |
| 25 | 21.7 | 3.15 | 1.757 / 47.9 | element 14 |
| 26 | 65.65 | 0.1 | air |  |
| 27 | 11.5 | 3.88 | 1.713 / 54 | element 15 |
| 28 | 36 | 1.59 | 1.80518 / 25.4 | element 16 |
| 29 | 8.13 | 6.29 | air |  |
| 30 | -13.8 | 1.72 | 1.7847 / 26.2 | element 17 |
| 31 | 49.46 | 3.9 | 1.6779 / 53.3 | element 18 |
| 32 | -18.66 | 1.76 | air |  |
| 33 | 137.39 | 2.36 | 1.66446 / 35.8 | element 19 |
| 34 | -31.92 | 0.1 | air |  |
| 35 | 21.42 | 1.8 | 1.5927 / 35.6 | element 20 |
| 36 | 1049.52 | 1.2 | air |  |
| 37 | infinity | 6.8 | 1.63854 / 55.4 | element 21 |
| 38 | infinity | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.239 | mm | 0.029 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 15.72 | mm | 0.0629 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 68.83 | mm | 0.275 | printed | Example 4 in text.md |
| f_a | focal length of group 1 | surfaces 1 to 8 | 61.14 | mm | 0.05 | printed | Example 4 in text.md |
| f_b | focal length of group 2 | surfaces 9 to 13 | -15.119 | mm | 0.05 | printed | Example 4 in text.md |
| f_c | focal length of group 3 | surfaces 14 to 19 | 35.714 | mm | 0.05 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A radius printed as 0. is a flat surface.
- The two thick plates of glass 1.63854 are prisms (for the finder and for splitting the light),
  given as glass blocks.
- The table was read by an AI from the text of the patent and traced before it was taken.
