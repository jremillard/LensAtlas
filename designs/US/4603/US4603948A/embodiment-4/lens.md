# Zoom lens, 11 elements, 29 to 48.3 mm, f/2.8

- lens: US4603948A/embodiment-4
- source: US4603948A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29 to 48.3
- f_number: 2.8
- half_field_deg: 36.7 to 24.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Large-aperture wide-angle zoom lens
system". It has 11 elements with spherical surfaces only. The focal length is 29 to 48.3 mm at
f/2.8, with a half field of 36.7 to 24.2 degrees. The table gives 2 positions.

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

| position | focal length | F-number | d8 | d21 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 29 | 2.8 | 31.04 | 37.60853 | 36.7 |
| 2 | 48.3 | 2.8 | 0.81 | 51.06008 | 24.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.89 | 4.3 | 1.8044 / 39.58 | element 1 |
| 2 | 493.22 | 0.1 | air |  |
| 3 | 102.53 | 2.3 | 1.79952 / 42.24 | element 2 |
| 4 | 23.11 | 10.36 | air |  |
| 5 | -191 | 1.9 | 1.61272 / 58.75 | element 3 |
| 6 | 38.98 | 1.6 | air |  |
| 7 | 35.87 | 4.9 | 1.8044 / 39.58 | element 4 |
| 8 | 490.18 | d8 | air |  |
| 9 | 53.95 | 3.2 | 1.6968 / 55.52 | element 5 |
| 10 | -141.55 | 2.7 | air |  |
| 11 | 30.36 | 6.78 | 1.6968 / 55.52 | element 6 |
| 12 | -36.77 | 3.37 | 1.7432 / 49.31 | element 7 |
| 13 | -130.49 | 2.5 | air |  |
| 14 | -37.62 | 1.93 | 1.7495 / 35.27 | element 8 |
| 15 | 34.22 | 1.7 | air |  |
| 16 | 301.36 | 1.69 | 1.80518 / 25.43 | element 9 |
| 17 | 41.2 | 1.79 | air |  |
| 18 | -71.62 | 2.31 | 1.6779 / 55.33 | element 10 |
| 19 | -32.95 | 0.1 | air |  |
| 20 | 129.72 | 3.8 | 1.51633 / 64.15 | element 11 |
| 21 | -25.74 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 48.3 | mm | 0.193 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half fields are half of the 73.4 and 48.4 degrees that the text names for the lenses of the
  patent.
- The focal length range is printed as 28 to 48 mm, but the printed spaces give 28.99 and 48.3 mm,
  as in the other embodiments of the patent (28.98 to 48.3 mm). These are used as expected values.
- The table was read by an AI from the text of the patent and traced before it was taken.
