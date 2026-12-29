# Zoom lens, 12 elements, 14.36 to 40.82 mm, f/1.6

- lens: US4712883A/example-1
- source: US4712883A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 40.82
- f_number: 1.6
- half_field_deg: 20.95 to 7.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus zoom lens". It has 12 elements
with spherical surfaces only. The focal length is 14.36 to 40.82 mm at f/1.6, with a half field of
20.95 to 7.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d27 |
|---|---|---|---|---|---|---|
| 1 | 14.36 | 1.6 | 20.95 | 1.54 | 14.78 | 5.404571 |
| 2 | 24.21 | 1.6 | not given | 10.21 | 9.64 | 5.403642 |
| 3 | 40.82 | 1.6 | 7.65 | 15.34 | 0.98 | 5.407358 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.05 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 36.607 | 7.95 | 1.58913 / 61 | element 2 |
| 3 | -96.757 | 0.12 | air |  |
| 4 | 27.396 | 4.95 | 1.58913 / 61 | element 3 |
| 5 | 116.339 | d5 | air |  |
| 6 | 5301.223 | 0.95 | 1.62299 / 58.2 | element 4 |
| 7 | 11.157 | 3.71 | air |  |
| 8 | -18.029 | 0.95 | 1.51633 / 64.1 | element 5 |
| 9 | 15.033 | 2.55 | 1.80518 / 25.4 | element 6 |
| 10 | 82.686 | d10 | air |  |
| 11 | 33.586 | 2.3 | 1.58913 / 61 | element 7 |
| 12 | -75.922 | 4.43 | air |  |
| 13 | infinity | 7.5 | 1.51633 / 64.1 |  |
| 14 | infinity | 2.5 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 17.676 | 3.57 | 1.7725 / 49.6 | element 8 |
| 17 | 148.995 | 1.25 | air |  |
| 18 | -24.104 | 4.05 | 1.84666 / 23.9 | element 9 |
| 19 | 31.936 | 4.54 | air |  |
| 20 | 94.976 | 4.33 | 1.53172 / 48.9 | element 10 |
| 21 | -19.343 | 1.06 | air |  |
| 22 | 23.092 | 3.58 | 1.7725 / 49.6 | element 11 |
| 23 | -43.434 | 2.92 | air |  |
| 24 | -20.912 | 0.92 | 1.80518 / 25.4 | element 12 |
| 25 | -91.507 | 5 | air |  |
| 26 | infinity | 6 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 24.21 | mm | 0.0968 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 40.82 | mm | 0.163 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the range from the small to the large angle, 15.3° first. The large angle
  belongs to the short focal length.
