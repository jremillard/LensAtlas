# Zoom lens, 16 elements, 29.2 to 84.1 mm, f/4

- lens: US4629294A/example-4
- source: US4629294A
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.2 to 84.1
- f_number: 4
- half_field_deg: 36.55 to 14.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 29.2 to 84.1 mm at f/4, with a half field of 36.55 to 14.45
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d22 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 29.2 | 4 | 36.55 | 1.792 | 17.096 | 1.223 | 42.048331 |
| 2 | 54 | 4 | not given | 13.143 | 8.456 | 6.563 | 51.048453 |
| 3 | 84.1 | 4 | 14.45 | 20.845 | 2.696 | 10.123 | 57.049098 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.078 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 47.832 | 1.7 | air |  |
| 3 | 56.028 | 8.5 | 1.65844 / 50.9 | element 2 |
| 4 | 310.84 | 0.1 | air |  |
| 5 | 40.625 | 8 | 1.6968 / 55.5 | element 3 |
| 6 | 362.284 | d6 | air |  |
| 7 | 151.116 | 1.1 | 1.883 / 40.8 | element 4 |
| 8 | 14.907 | 4.2 | air |  |
| 9 | -61.032 | 3.4 | 1.80518 / 25.4 | element 5 |
| 10 | -14.342 | 1 | 1.863 / 41.5 | element 6 |
| 11 | 143.371 | 1.84 | air |  |
| 12 | 31.333 | 3 | 1.84666 / 23.9 | element 7 |
| 13 | 68.144 | d13 | air |  |
| 14 | 111.716 | 2.5 | 1.65844 / 50.9 | element 8 |
| 15 | -62.708 | 0.09 | air |  |
| 16 | 37.955 | 2 | 1.72342 / 38 | element 9 |
| 17 | 199.391 | 0.09 | air |  |
| 18 | 17.971 | 5.86 | 1.51742 / 52.4 | element 10 |
| 19 | -112.023 | 4.65 | 1.84666 / 23.9 | element 11 |
| 20 | 15.395 | 2.2 | air |  |
| 21 | -164.076 | 2.61 | 1.67003 / 47.3 | element 12 |
| 22 | -33.457 | d22 | air |  |
| 23 | -38.543 | 1 | 1.7725 / 49.6 | element 13 |
| 24 | 60.111 | 3.4 | 1.51742 / 52.4 | element 14 |
| 25 | -56.694 | 0.1 | air |  |
| 26 | 73.843 | 6 | 1.56883 / 56.3 | element 15 |
| 27 | -20.682 | 1 | 1.72916 / 54.7 | element 16 |
| 28 | -28.845 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.2 | mm | 0.117 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 84.1 | mm | 0.336 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
