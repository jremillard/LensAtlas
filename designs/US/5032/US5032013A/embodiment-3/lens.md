# Camera lens, 16 elements, 36 mm, f/3.5

- lens: US5032013A/embodiment-3
- source: US5032013A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.5
- half_field_deg: 32.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 36 mm at f/3.5, with a half field of 32.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.464 | 1.3 | 1.7847 / 26.1 | element 1 |
| 2 | 55.67 | 0.4 | air |  |
| 3 | 60.85 | 7 | 1.60311 / 60.7 | element 2 |
| 4 | -126.45 | 0.1 | air |  |
| 5 | 32.52 | 3.9 | 1.60311 / 60.7 | element 3 |
| 6 | 62.803 | 0.85 | air |  |
| 7 | 74.1 | 1 | 1.79668 / 45.5 | element 4 |
| 8 | 17.1 | 3.15 | air |  |
| 9 | -235.4 | 3.5 | 1.80518 / 25.4 | element 5 |
| 10 | -19.92 | 1 | 1.79668 / 45.5 | element 6 |
| 11 | -157.464 | 2.7 | air |  |
| 12 | -22.2 | 0.9 | 1.713 / 54 | element 7 |
| 13 | 16.65 | 3.4 | 1.79631 / 40.9 | element 8 |
| 14 | -1280.015 | 12.84 | air |  |
| 15 | 89 | 4.2 | 1.713 / 54 | element 9 |
| 16 | -23.8 | 0.3 | air |  |
| 17 | -21.2 | 1.3 | 1.80518 / 25.4 | element 10 |
| 18 | -40.083 | 0.1 | air |  |
| 19 | 31.6 | 2.5 | 1.56883 / 56 | element 11 |
| 20 | 46.947 | 12.63 | air |  |
| 21 | 22.22 | 4 | 1.56384 / 60.8 | element 12 |
| 22 | 36.9 | 1.5 | 1.79631 / 40.9 | element 13 |
| 23 | 21.2 | 2 | air |  |
| 24 | 70.6 | 4 | 1.51835 / 60.3 | element 14 |
| 25 | -31.6 | 0.1 | air |  |
| 26 | -189.871 | 5.5 | 1.56384 / 60.8 | element 15 |
| 27 | -16.261 | 1.4 | 1.79668 / 45.5 | element 16 |
| 28 | -68.32 | 50.18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
