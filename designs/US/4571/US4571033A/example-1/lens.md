# Zoom lens, 15 elements, 36 to 130.76 mm, f/4

- lens: US4571033A/example-1
- source: US4571033A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 130.76
- f_number: 4
- half_field_deg: 31 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 36 to 130.76 mm at f/4, with a half field of 31 to 9.4 degrees.
The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d27 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 4 | 31 | 3.03 | 29.34 | 2 | 48.071515 |
| 2 | 63.51 | 4 | not given | 16.49 | 16.07 | 15.27 | 48.07235 |
| 3 | 130.76 | 4 | 9.4 | 31.3 | 0.28 | 31.06 | 48.072486 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.314 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 52.192 | 0.02 | air |  |
| 3 | 53.844 | 6.54 | 1.6968 / 55.5 | element 2 |
| 4 | 458.722 | 0.12 | air |  |
| 5 | 89.367 | 4.44 | 1.6968 / 55.5 | element 3 |
| 6 | 2920.068 | d6 | air |  |
| 7 | -520.762 | 1.06 | 1.883 / 40.8 | element 4 |
| 8 | 22.581 | 7.26 | air |  |
| 9 | -81.293 | 0.9 | 1.834 / 37.2 | element 5 |
| 10 | 23.882 | 3.2 | 1.84666 / 23.9 | element 6 |
| 11 | -1167.579 | 0.12 | air |  |
| 12 | 33.756 | 3.2 | 1.80518 / 25.4 | element 7 |
| 13 | 52.467 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 49.976 | 3.2 | 1.883 / 40.8 | element 8 |
| 16 | -292.389 | 0.12 | air |  |
| 17 | 25.873 | 6.2 | 1.6393 / 44.9 | element 9 |
| 18 | -54.613 | 3.5 | 1.84666 / 23.9 | element 10 |
| 19 | 47.829 | 0.59 | air |  |
| 20 | 60.382 | 2.85 | 1.49831 / 65 | element 11 |
| 21 | 104.765 | 1.05 | air |  |
| 22 | -173.517 | 3.38 | 1.8061 / 40.9 | element 12 |
| 23 | 25.605 | 4.04 | air |  |
| 24 | 90.462 | 3.09 | 1.48749 / 70.1 | element 13 |
| 25 | -31.882 | 0.12 | air |  |
| 26 | 100.106 | 4.21 | 1.618 / 63.4 | element 14 |
| 27 | -729.101 | d27 | air |  |
| 28 | -215.445 | 2.8 | 1.618 / 63.4 | element 15 |
| 29 | -108.605 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 63.51 | mm | 0.254 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 130.76 | mm | 0.523 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints 2ω = 18.8°-62.0°, in the wrong order.
