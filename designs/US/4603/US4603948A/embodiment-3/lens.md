# Zoom lens, 11 elements, 28.98 to 48.3 mm, f/2.8

- lens: US4603948A/embodiment-3
- source: US4603948A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.98 to 48.3
- f_number: 2.8
- half_field_deg: 36.7 to 24.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Large-aperture wide-angle zoom lens
system". It has 11 elements with spherical surfaces only. The focal length is 28.98 to 48.3 mm at
f/2.8, with a half field of 36.7 to 24.2 degrees. The table gives 3 positions.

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
| 1 | 28.98 | 2.8 | 31.44 | 37.53806 | 36.7 |
| 2 | 37.41 | 2.8 | 14.2 | 43.3764 | not given |
| 3 | 48.3 | 2.8 | 0.83 | 50.92449 | 24.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.081 | 4.3 | 1.804 / 39.58 | element 1 |
| 2 | 500.83 | 0.1 | air |  |
| 3 | 101.646 | 2.3 | 1.79952 / 42.24 | element 2 |
| 4 | 22.962 | 10.94 | air |  |
| 5 | -149.484 | 1.91 | 1.61272 / 58.75 | element 3 |
| 6 | 40.481 | 1.21 | air |  |
| 7 | 36.257 | 4.5 | 1.8044 / 39.6 | element 4 |
| 8 | 1331.308 | d8 | air |  |
| 9 | 51.611 | 2.8 | 1.6968 / 55.5 | element 5 |
| 10 | -159.305 | 2.7 | air |  |
| 11 | 31.441 | 6.94 | 1.6968 / 55.5 | element 6 |
| 12 | -30.955 | 3.37 | 1.7432 / 49.3 | element 7 |
| 13 | -124.705 | 2.7 | air |  |
| 14 | -37.439 | 1.93 | 1.7495 / 35.3 | element 8 |
| 15 | 35.264 | 1.5 | air |  |
| 16 | 190.522 | 1.93 | 1.80518 / 25.4 | element 9 |
| 17 | 39.912 | 1.79 | air |  |
| 18 | -62.347 | 2.59 | 1.6779 / 55.3 | element 10 |
| 19 | -32.103 | 0.19 | air |  |
| 20 | 115.799 | 3.18 | 1.51633 / 64.15 | element 11 |
| 21 | -26.387 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.98 | mm | 0.116 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 37.41 | mm | 0.15 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half fields are half of the 73.4 and 48.4 degrees that the text names for the lenses of the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
