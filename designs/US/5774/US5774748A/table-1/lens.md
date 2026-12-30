# Zoom lens, 7 elements, 39 to 102 mm, f/3.9 to 10

- lens: US5774748A/table-1
- source: US5774748A
- example: Table 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 102
- f_number: 3.9 to 10
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens barrel and camera
having such a barret". It has 7 elements with spherical surfaces only. The focal length is 39 to 102
mm at f/3.9 to 10. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39 | 3.9 | not given | 12.56 | 9.457427 |
| 2 | 102 | 10 | not given | 2.59 | 63.111367 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.55 | 2.1 | 1.48749 / 70.2 | element 1 |
| 2 | 42.627 | 1.65 | air |  |
| 3 | -15.428 | 1.66 | 1.834 / 37.2 | element 2 |
| 4 | -30.458 | 3.06 | air |  |
| 5 | 631.122 | 2.8 | 1.51633 / 64.1 | element 3 |
| 6 | -16.98 | 0.1 | air |  |
| 7 | 91.952 | 3.42 | 1.53996 / 59.5 | element 4 |
| 8 | -11.244 | 1.6 | 1.804 / 46.6 | element 5 |
| 9 | -23.784 | d9 | air |  |
| 10 | -42.469 | 2.5 | 1.58547 / 29.9 | element 6 |
| 11 | -26.49 | 5.04 | air |  |
| 12 | -10.416 | 1.5 | 1.71299 / 53.9 | element 7 |
| 13 | -48.829 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 102 | mm | 0.408 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
