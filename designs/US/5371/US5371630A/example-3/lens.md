# Zoom lens, 13 elements, 5.5 to 42 mm, f/1.2 to 1.3

- lens: US5371630A/example-3
- source: US5371630A
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 42
- f_number: 1.2 to 1.3
- half_field_deg: 27.9 to 3.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kabushiki Kaisha from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 5.5 to 42 mm at f/1.2 to 1.3, with a half field of
27.9 to 3.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 1.2 | 27.9 | 0.8 | 21.75 | 1.01 | 4.030118 |
| 2 | 16 | 1.2 | 10.2 | 14 | 5.86 | 3.7 | 4.030771 |
| 3 | 42 | 1.3 | 3.9 | 20.48 | 2.02 | 1.06 | 4.02627 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.693 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 26.447 | 6.02 | 1.60311 / 60.7 | element 2 |
| 3 | 1420.486 | 0.1 | air |  |
| 4 | 25.433 | 4.04 | 1.6968 / 55.5 | element 3 |
| 5 | 74.022 | d5 | air |  |
| 6 | 29.638 | 1 | 1.804 / 46.6 | element 4 |
| 7 | 6.353 | 3.75 | air |  |
| 8 | -16.704 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 26.633 | 0.1 | air |  |
| 10 | 15.299 | 2.15 | 1.84666 / 23.8 | element 6 |
| 11 | 883.179 | d11 | air |  |
| 12 | -19.85 | 1 | 1.69917 / 48.6 | element 7 |
| 13 | -1108.433 | d13 | air |  |
| 14 | 161.168 | 3.19 | 1.7725 / 49.6 | element 8 |
| 15 | -15.089 | 0.1 | air |  |
| 16 | 18.854 | 2.43 | 1.7725 / 49.6 | element 9 |
| 17 | -78.142 | 1.39 | air |  |
| 18 | -17.347 | 1 | 1.84666 / 23.8 | element 10 |
| 19 | -58.098 | 1.2 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 | stop |
| 21 | infinity | 5.88 | air |  |
| 22 | 14.395 | 2.25 | 1.5648 / 49.5 | element 11 |
| 23 | -32.877 | 0.1 | air |  |
| 24 | 24.407 | 0.8 | 1.84666 / 23.8 | element 12 |
| 25 | 7.277 | 1.01 | air |  |
| 26 | 13.957 | 1.5 | 1.7725 / 49.6 | element 13 |
| 27 | -52.94 | 1.9 | air |  |
| 28 | infinity | 4.7 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.03 | mm | 0.0161 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.03 | mm | 0.0161 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.03 | mm | 0.021 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the two parts of the fourth lens group, where the flat plate
  stands.
