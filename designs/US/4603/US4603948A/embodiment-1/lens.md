# Zoom lens, 11 elements, 28.98 to 48.3 mm, f/2.8

- lens: US4603948A/embodiment-1
- source: US4603948A
- example: Embodiment 1 in text.md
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

| position | focal length | F-number | d8 | d22 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 28.98 | 2.8 | 30.51 | 37.67296 | 36.7 |
| 2 | 37.41 | 2.8 | 13.88 | 43.10594 | not given |
| 3 | 48.3 | 2.8 | 0.99 | 50.1244 | 24.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.46 | 4.3 | 1.79952 / 42.24 | element 1 |
| 2 | 132.183 | 0.1 | air |  |
| 3 | 71.22 | 2.3 | 1.79952 / 42.24 | element 2 |
| 4 | 21.62 | 10.16 | air |  |
| 5 | -134.878 | 1.9 | 1.61272 / 58.75 | element 3 |
| 6 | 35.017 | 0.68 | air |  |
| 7 | 31.687 | 4.5 | 1.8044 / 39.58 | element 4 |
| 8 | 863.805 | d8 | air |  |
| 9 | 105.586 | 2.8 | 1.6779 / 55.33 | element 5 |
| 10 | -73.593 | 2.7 | air |  |
| 11 | 23.548 | 3.11 | 1.6779 / 55.33 | element 6 |
| 12 | 60.879 | 0.1 | air |  |
| 13 | 46.676 | 3.24 | 1.7432 / 49.31 | element 7 |
| 14 | 200.793 | 2.36 | air |  |
| 15 | -52.334 | 1.93 | 1.7495 / 35.27 | element 8 |
| 16 | 35.412 | 1.5 | air |  |
| 17 | 136.095 | 1.93 | 1.80518 / 25.43 | element 9 |
| 18 | 30.396 | 1.79 | air |  |
| 19 | -261.802 | 2.5 | 1.6779 / 55.33 | element 10 |
| 20 | -34.223 | 0.19 | air |  |
| 21 | -142.74 | 3.18 | 1.51633 / 64.15 | element 11 |
| 22 | -25.703 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.98 | mm | 0.116 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 37.41 | mm | 0.15 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half fields are half of the 73.4 and 48.4 degrees that the text names for the lenses of the
  patent.
- The table numbers two surfaces r_12. They are counted on here, so the later surfaces are one
  higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
