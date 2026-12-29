# Zoom lens, 15 elements, 71.8 to 196.1 mm, f/4.5

- lens: US4702567A/example-2
- source: US4702567A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.8 to 196.1
- f_number: 4.5
- half_field_deg: 16.75 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 71.8 to 196.1 mm at f/4.5, with a half field of 16.75 to 6.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d14 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 71.8 | 4.5 | 16.75 | 0.27 | 31.96 | 18.89 | 16.16 | 43.74 | 52.4993 |
| 2 | 136.7 | 4.5 | not given | 39.9 | 17.92 | 2.44 | 9.21 | 50.69 | 52.510307 |
| 3 | 196.1 | 4.5 | 6.3 | 50.06 | 4.96 | 7.58 | 7.43 | 52.47 | 52.521747 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.5 | 2.2 | 1.80518 / 25.4 | element 1 |
| 2 | 77.96 | 6.5 | 1.618 / 63.4 | element 2 |
| 3 | 348.6 | 0.1 | air |  |
| 4 | 86.98 | 5 | 1.618 / 63.4 | element 3 |
| 5 | 951.8 | d5 | air |  |
| 6 | 279.54 | 1.5 | 1.6968 / 55.5 | element 4 |
| 7 | 38.6 | 5.61 | air |  |
| 8 | -39.44 | 1.5 | 1.6935 / 53.2 | element 5 |
| 9 | 53.74 | 3.4 | 1.84666 / 23.9 | element 6 |
| 10 | -493.02 | d10 | air |  |
| 11 | 107.84 | 6 | 1.788 / 47.4 | element 7 |
| 12 | -22.83 | 0.8 | 1.85026 / 32.3 | element 8 |
| 13 | -75.83 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -469.3 | 2.8 | 1.6968 / 55.5 | element 9 |
| 16 | -74.68 | 0.12 | air |  |
| 17 | 34.84 | 4.8 | 1.6968 / 55.5 | element 10 |
| 18 | -90.13 | 1.5 | 1.85026 / 32.3 | element 11 |
| 19 | 70.06 | 0.9 | air |  |
| 20 | 381.99 | 1 | 1.7725 / 49.6 | element 12 |
| 21 | 28.93 | 3 | 1.84666 / 23.9 | element 13 |
| 22 | 36.87 | d22 | air |  |
| 23 | -45.55 | 1.88 | 1.6727 / 32.1 | element 14 |
| 24 | -60.76 | 0.19 | air |  |
| 25 | 232.13 | 4.71 | 1.713 / 53.8 | element 15 |
| 26 | -90.19 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.8 | mm | 0.287 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 136.7 | mm | 0.547 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 196.1 | mm | 0.784 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the range from the small to the large angle, 12.6° first. The large angle
  belongs to the short focal length.
