# Zoom lens, 14 elements, 5.97 to 56.3 mm, f/1.2 to 1.7

- lens: US5282089A/example-2
- source: US5282089A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.97 to 56.3
- f_number: 1.2 to 1.7
- half_field_deg: 26.6 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 5.97 to 56.3 mm at f/1.2 to 1.7, with a half field of
26.6 to 3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 1.2 | 26.6 | 0.8 | 16.84 | 7.42 | 5.117858 |
| 2 | 56.3 | 1.7 | 3 | 19.39 | 4.87 | 0.8 | 5.113864 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.276 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 25.791 | 9.7 | 1.60311 / 60.7 | element 2 |
| 3 | infinity | 0.1 | air |  |
| 4 | 26.671 | 5 | 1.7725 / 49.6 | element 3 |
| 5 | 95.465 | d5 | air |  |
| 6 | 47.529 | 1.2 | 1.804 / 46.6 | element 4 |
| 7 | 7.254 | 4.3 | air |  |
| 8 | -17.826 | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 26.926 | 0.1 | air |  |
| 10 | 17.025 | 2.2 | 1.84666 / 23.9 | element 6 |
| 11 | -91.044 | d11 | air |  |
| 12 | -19.197 | 1.2 | 1.6968 / 55.5 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 3.8 | air |  |
| 16 | 27.652 | 5.8 | 1.65844 / 50.9 | element 8 |
| 17 | -24.904 | 0.1 | air |  |
| 18 | 20.248 | 4 | 1.51633 / 64.1 | element 9 |
| 19 | -99.164 | 1.75 | air |  |
| 20 | -18.242 | 1.2 | 1.84666 / 23.9 | element 10 |
| 21 | infinity | 0.1 | air |  |
| 22 | 12.195 | 5.1 | 1.51633 / 64.1 | element 11 |
| 23 | -97.894 | 2.57 | air |  |
| 24 | 40.709 | 1.2 | 1.7859 / 44.2 | element 12 |
| 25 | 7.554 | 1.4 | air |  |
| 26 | 15.613 | 2.2 | 1.48749 / 70.2 | element 13 |
| 27 | -104.358 | 0.1 | air |  |
| 28 | 10.405 | 2.8 | 1.48749 / 70.2 | element 14 |
| 29 | infinity | 1 | air |  |
| 30 | infinity | 4.7 | 1.49782 / 66.8 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.12 | mm | 0.0205 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 56.3 | mm | 0.225 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.12 | mm | 0.0281 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
