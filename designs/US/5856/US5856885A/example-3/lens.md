# Zoom lens, 16 elements, 1.0017 to 13.413 mm, f/2.05 to 2.05

- lens: US5856885A/example-3
- source: US5856885A
- example: TABLE III in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.0017 to 13.413
- f_number: 2.05 to 2.05
- half_field_deg: 31.3 to 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 1.0017 to 13.413 mm at f/2.05 to 2.05, with a half
field of 31.3 to 2.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d20 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.0017 | 2.05 | 31.3 | 0.29 | 8.105 | 0.485 | 1.689 | 1.990017 |
| 2 | 3.6736 | 2.42 | 8.9 | 5.347 | 3.048 | 1.381 | 0.792 | 1.993404 |
| 3 | 13.413 | 2.05 | 2.5 | 7.852 | 0.543 | 0.485 | 1.688 | 1.993329 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.32 | 0.349 | 1.84666 / 23.8 | element 1 |
| 2 | 8.945 | 1.463 | 1.6968 / 55.5 | element 2 |
| 3 | -121.363 | 0.019 | air |  |
| 4 | 8.285 | 0.887 | 1.7725 / 49.6 | element 3 |
| 5 | 19.815 | d5 | air |  |
| 6 | 10.899 | 0.146 | 1.834 / 37.2 | element 4 |
| 7 | 1.768 | 0.854 | air |  |
| 8 | -7.538 | 0.146 | 1.834 / 37.2 | element 5 |
| 9 | 5.142 | 0.019 | air |  |
| 10 | 3.181 | 0.836 | 1.84666 / 23.8 | element 6 |
| 11 | -4.505 | 0.047 | air |  |
| 12 | -3.894 | 0.146 | 1.834 / 37.2 | element 7 |
| 13 | 102.131 | d13 | air |  |
| 14 | -3.01 | 0.116 | 1.72916 / 54.7 | element 8 |
| 15 | -20.893 | d15 | air |  |
| 16 | 6.102 | 0.466 | 1.84666 / 23.8 | element 9 |
| 17 | -8.822 | 0.019 | air |  |
| 18 | 6.961 | 0.655 | 1.48749 / 70.2 | element 10 |
| 19 | -3.941 | 0.155 | 1.80518 / 25.4 | element 11 |
| 20 | 4.847 | d20 | air |  |
| 21 | 7.162 | 0.464 | 1.84666 / 23.8 | element 12 |
| 22 | -12.236 | 1.152 | air |  |
| 23 | 6.803 | 0.165 | 1.7725 / 49.6 | element 13 |
| 24 | 2.69 | 0.105 | air |  |
| 25 | 3.423 | 1.354 | 1.48749 / 70.2 | element 14 |
| 26 | -2.096 | 0.165 | 1.7552 / 27.5 | element 15 |
| 27 | -8.6 | 0.218 | air |  |
| 28 | 6.711 | 0.95 | 1.48749 / 70.2 | element 16 |
| 29 | -3.685 | 0 | air |  |
| 30 | infinity | 4.076 | 1.70154 / 41.1 | beam splitter block |
| 31 | infinity | 1.31 | 1.51633 / 64.1 | beam splitter block |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f2_fw | focal length of lens group 2 (surfaces 6 to 13) divided by that of the whole lens in position 1 |  | -2.23 |  | 0.0178 | printed | TABLE III in text.md |
| f3_fw | focal length of lens group 3 (surfaces 14 to 15) divided by that of the whole lens in position 1 |  | -4.82 |  | 0.0386 | printed | TABLE III in text.md |
| f5_fw | focal length of lens group 5 (surfaces 21 to 29) divided by that of the whole lens in position 1 |  | 4.24 |  | 0.0339 | printed | TABLE III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the third and the fourth lens group but does not print the
  distance. The first surface of the fourth group is used.
- The patent prints no focal lengths. They are calculated here; the lens is scaled to a shortest
  focal length of 1 mm.
- D_22 is printed as 0.152, also in the claim. Used here: 1.152. As printed, the ratios of the focal
  lengths below miss by 4 to 7 percent; with 1.152 all four fit within 0.5 percent, and the lens is
  sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
