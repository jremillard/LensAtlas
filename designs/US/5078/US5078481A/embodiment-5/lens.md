# Camera lens, 11 elements, 36.19 mm, f/3.6

- lens: US5078481A/embodiment-5
- source: US5078481A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.19
- f_number: 3.6
- half_field_deg: 30.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Magnification changing lens". It has 11
elements with spherical surfaces only. The focal length is 36.19 mm at f/3.6, with a half field of
30.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -108.75 | 1.75 | 1.83481 / 42.7 | element 1 |
| 2 | 26.52 | 2.5 | air |  |
| 3 | 30.55 | 4.7 | 1.74077 / 27.8 | element 2 |
| 4 | 391.32 | 26.09 | air |  |
| 5 | 38.53 | 3.17 | 1.51633 / 64.1 | element 3 |
| 6 | -85.8 | 0.2 | air |  |
| 7 | 26.78 | 4.73 | 1.58267 / 46.4 | element 4 |
| 8 | -31.69 | 1.71 | 1.84666 / 23.9 | element 5 |
| 9 | 126.19 | 5.74 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 62.28 | 1.08 | 1.834 / 37.2 | element 6 |
| 12 | 21.92 | 1.18 | air |  |
| 13 | 39.71 | 2.95 | 1.68893 / 31.1 | element 7 |
| 14 | -52.35 | 14.12 | air |  |
| 15 | 82.28 | 3.5 | 1.58144 / 40.8 | element 8 |
| 16 | -35.3 | 0.1 | air |  |
| 17 | 384.26 | 1.3 | 1.834 / 37.2 | element 9 |
| 18 | 35.12 | 5.96 | air |  |
| 19 | -15.29 | 1.5 | 1.60311 / 60.7 | element 10 |
| 20 | -53.93 | 1 | air |  |
| 21 | -117 | 2 | 1.60311 / 60.7 | element 11 |
| 22 | -192.4 | 6.970821 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.19 | mm | 0.145 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 14, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
