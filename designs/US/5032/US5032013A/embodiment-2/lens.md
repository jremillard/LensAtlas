# Camera lens, 15 elements, 36 mm, f/3.4

- lens: US5032013A/embodiment-2
- source: US5032013A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.4
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 36 mm at f/3.4, with a half field of 32.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.408 | 1.4 | 1.80458 / 25.5 | element 1 |
| 2 | 53.415 | 7.2 | 1.60311 / 60.7 | element 2 |
| 3 | -139.017 | 0.1 | air |  |
| 4 | 34.337 | 3.8 | 1.5168 / 64.1 | element 3 |
| 5 | 78.487 | 3.04 | air |  |
| 6 | 740.488 | 1 | 1.80411 / 46.5 | element 4 |
| 7 | 16.353 | 3.5 | air |  |
| 8 | -46.916 | 1 | 1.80411 / 46.5 | element 5 |
| 9 | 52.784 | 0.1 | air |  |
| 10 | 27.752 | 4 | 1.59507 / 35.5 | element 6 |
| 11 | -35.267 | 0.7 | air |  |
| 12 | -21.856 | 1 | 1.80411 / 46.5 | element 7 |
| 13 | 52.675 | 2.45 | 1.86074 / 23 | element 8 |
| 14 | -67.847 | 11.33 | air |  |
| 15 | 40.454 | 4.7 | 1.6516 / 58.5 | element 9 |
| 16 | -27.938 | 0.7 | air |  |
| 17 | -22.564 | 1.3 | 1.79504 / 28.6 | element 10 |
| 18 | -71.186 | 0.1 | air |  |
| 19 | 60.948 | 2.5 | 1.5168 / 64.1 | element 11 |
| 20 | -374.469 | 6.78 | air |  |
| 21 | 23.344 | 9 | 1.5168 / 64.1 | element 12 |
| 22 | 21.651 | 2 | air |  |
| 23 | 76.755 | 4.2 | 1.5186 / 69.9 | element 13 |
| 24 | -30.615 | 0.1 | air |  |
| 25 | 31.683 | 4.4 | 1.5168 / 64.1 | element 14 |
| 26 | -47.253 | 1.6 | air |  |
| 27 | -22.423 | 1.4 | 1.86994 / 39.8 | element 15 |
| 28 | 239.363 | 40.98 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
