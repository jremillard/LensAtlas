# Zoom lens, 11 elements, 71.4 to 294 mm, f/4.71 to 6.4

- lens: US10698189B2/example-3
- source: US10698189B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.71 to 6.4
- half_field_deg: 11.39 to 2.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and variable magnification optical system manufacturing method". It has 11 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/4.71 to 6.4, with a half field of
11.39 to 2.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.71 | 11.39 | 3.117 | 28.867 | 8.442 | 38.51299 |
| 2 | 105 | 4.72 | 7.64 | 26.926 | 23.778 | 10.483 | 38.71764 |
| 3 | 294 | 6.4 | 2.72 | 51.633 | 2 | 14.781 | 64.516894 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.181 | 5.916 | 1.5168 / 63.88 | element 1 |
| 2 | -865.935 | 0.515 | air |  |
| 3 | 123.87 | 1.5 | 1.62004 / 36.4 | element 2 |
| 4 | 37.628 | 8.227 | 1.5168 / 63.88 | element 3 |
| 5 | 402.325 | d5 | air |  |
| 6 | -104.719 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 19.124 | 4.14 | 1.80518 / 25.45 | element 5 |
| 8 | 65.634 | 2.236 | air |  |
| 9 | -50.951 | 1 | 1.8061 / 40.97 | element 6 |
| 10 | 160.536 | d10 | air |  |
| 11 | 102.843 | 3.727 | 1.5168 / 63.88 | element 7 |
| 12 | -48.859 | d12 | air |  |
| 13 | 38.795 | 5.043 | 1.48749 / 70.31 | element 8 |
| 14 | -39.042 | 1 | 1.80518 / 25.45 | element 9 |
| 15 | -165.709 | 1.62 | air |  |
| 16 | infinity | 46.334 | air | stop |
| 17 | 103.4 | 3.4 | 1.6727 / 32.19 | element 10 |
| 18 | -36.557 | 1.727 | air |  |
| 19 | -27.83 | 1 | 1.7725 / 49.62 | element 11 |
| 20 | 154.941 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.51 | mm | 0.154 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.72 | mm | 0.155 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.52 | mm | 0.258 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
