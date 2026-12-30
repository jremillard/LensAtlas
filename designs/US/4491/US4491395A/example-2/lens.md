# Zoom lens, 14 elements, 11.377 to 64 mm, f/1.7

- lens: US4491395A/example-2
- source: US4491395A
- example: Example 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.377 to 64
- f_number: 1.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 11.377 to 64 mm at f/1.7. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d12 | d14 | d32 |
|---|---|---|---|---|---|---|
| 1 | 11.377 | 1.7 | 1.2 | 44.63 | 2 | 9.512832 |
| 2 | 30 | 1.7 | 29.814 | 9.264 | 8.753 | 9.512553 |
| 3 | 64 | 1.7 | 43.257 | 2.596 | 1.977 | 9.512788 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -282.196 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 77.48 | 6.81 | air |  |
| 3 | 229.782 | 6.19 | 1.7725 / 49.7 | element 2 |
| 4 | -107.048 | 0.15 | air |  |
| 5 | 55.341 | 8.32 | 1.7725 / 49.7 | element 3 |
| 6 | -1225 | d6 | air |  |
| 7 | 780.744 | 1.38 | 1.788 / 47.4 | element 4 |
| 8 | 18.346 | 5.29 | air |  |
| 9 | -50.752 | 1.38 | 1.72916 / 54.7 | element 5 |
| 10 | 37.714 | 1.5 | air |  |
| 11 | 34 | 3.99 | 1.80518 / 25.4 | element 6 |
| 12 | -263.618 | d12 | air |  |
| 13 | -80.922 | 1.2 | 1.56873 / 63.2 | element 7 |
| 14 | 119.14 | d14 | air |  |
| 15 | infinity | 8 | 1.55963 / 61.2 | plate |
| 16 | infinity | 3 | air |  |
| 17 | 234 | 3.7 | 1.7725 / 49.7 | element 8 |
| 18 | -51.627 | 1.2 | air |  |
| 19 | 21.054 | 5.47 | 1.618 / 63.4 | element 9 |
| 20 | 91.9 | 0.15 | air |  |
| 21 | 28.799 | 4.87 | 1.48749 / 70.1 | element 10 |
| 22 | 96.017 | 1.96 | air |  |
| 23 | -102.539 | 1.2 | 1.80518 / 25.4 | element 11 |
| 24 | 60.691 | 10.26 | air |  |
| 25 | 66.762 | 1.18 | 1.84666 / 23.9 | element 12 |
| 26 | 13.636 | 2.83 | air |  |
| 27 | 58 | 3 | 1.6968 / 55.5 | element 13 |
| 28 | -52.2 | 0.1 | air |  |
| 29 | 14.449 | 5.02 | 1.48749 / 70.1 | element 14 |
| 30 | 105.925 | 3.33 | air |  |
| 31 | infinity | 5.5 | 1.51633 / 64.1 | plate |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.377 | mm | 0.0455 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls this table "Example 1" a second time.
- Misprint corrected: the radius of surface 18 has lost its minus sign. All focal lengths then
  follow and the image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
