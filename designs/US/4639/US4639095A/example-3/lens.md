# Zoom lens, 11 elements, 77.85 to 193.77 mm, f/4.5

- lens: US4639095A/example-3
- source: US4639095A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 77.85 to 193.77
- f_number: 4.5
- half_field_deg: 17.25 to 38.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Telephoto zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 77.85 to 193.77 mm at f/4.5, with a half field of 17.25
to 38.92 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d20 |
|---|---|---|---|---|---|---|
| 1 | 77.85 | 4.5 | 17.25 | 2.373 | 14 | 62.869841 |
| 2 | 148.37 | 4.5 | not given | 37.119 | 6.255 | 62.871116 |
| 3 | 193.77 | 4.5 | 38.925 | 46.104 | 1.269 | 62.875928 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.87 | 2.2 | 1.80518 / 25.4 | element 1 |
| 2 | 50.31 | 6.68 | 1.61484 / 51.2 | element 2 |
| 3 | 330.67 | 0.12 | air |  |
| 4 | 114.15 | 3.01 | 1.60311 / 60.7 | element 3 |
| 5 | -685.53 | d5 | air |  |
| 6 | -275.46 | 1.45 | 1.804 / 46.6 | element 4 |
| 7 | 47.55 | 3.14 | air |  |
| 8 | -40.1 | 1.45 | 1.804 / 46.6 | element 5 |
| 9 | 26.48 | 3.79 | 1.84666 / 23.9 | element 6 |
| 10 | 1790.39 | d10 | air |  |
| 11 | 266.51 | 2.66 | 1.6935 / 53.2 | element 7 |
| 12 | -60.96 | 0.15 | air |  |
| 13 | 47.49 | 4.63 | 1.67003 / 47.3 | element 8 |
| 14 | -38.51 | 1.29 | 1.84666 / 23.9 | element 9 |
| 15 | -1590.54 | 1.3 | air |  |
| 16 | infinity | 34.65 | air | stop |
| 17 | 108.18 | 3.63 | 1.58913 / 61 | element 10 |
| 18 | -92.22 | 13.44 | air |  |
| 19 | -30.24 | 3.2 | 1.62374 / 47.1 | element 11 |
| 20 | -57.26 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.85 | mm | 0.311 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 148.37 | mm | 0.593 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 193.77 | mm | 0.775 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
