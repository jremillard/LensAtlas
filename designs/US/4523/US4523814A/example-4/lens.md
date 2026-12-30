# Zoom lens, 14 elements, 28.792 to 131.983 mm

- lens: US4523814A/example-4
- source: US4523814A
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.792 to 131.983
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements
with spherical surfaces only. The focal length is 28.792 to 131.983 mm. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d12 | d16 | d26 |
|---|---|---|---|---|---|
| 1 | 28.792 | 1.197 | 17.381 | 17.059 | 40.864828 |
| 2 | 49.991 | 14.609 | 11.386 | 10.276 | 51.455655 |
| 3 | 102.978 | 28.195 | 5.101 | 3.007 | 66.864833 |
| 4 | 131.983 | 36.892 | 3.197 | 0.794 | 57.390183 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 257.656 | 2 | 1.84666 / 23.9 | element 1 |
| 2 | 63.576 | 9.1 | 1.72916 / 54.7 | element 2 |
| 3 | -555.009 | 0.15 | air |  |
| 4 | 57.585 | 5.8 | 1.883 / 40.8 | element 3 |
| 5 | 158.336 | d5 | air |  |
| 6 | 194.661 | 1.2 | 1.883 / 40.8 | element 4 |
| 7 | 17.157 | 5.96 | air |  |
| 8 | -111.536 | 1.3 | 1.883 / 40.8 | element 5 |
| 9 | 59.238 | 0.1 | air |  |
| 10 | 26.088 | 7.41 | 1.7847 / 26.2 | element 6 |
| 11 | -20.752 | 1.2 | 1.883 / 40.8 | element 7 |
| 12 | 66.129 | d12 | air |  |
| 13 | 27.122 | 1.5 | 1.84666 / 23.9 | element 8 |
| 14 | 24.218 | 2 | air |  |
| 15 | 38.908 | 2.8 | 1.618 / 63.4 | element 9 |
| 16 | -278.161 | d16 | air |  |
| 17 | 29.183 | 6.95 | 1.804 / 46.6 | element 10 |
| 18 | -72.819 | 1.6 | air |  |
| 19 | -38.303 | 13.22 | 1.80518 / 25.4 | element 11 |
| 20 | 38.079 | 2.2 | air |  |
| 21 | 137.72 | 3.23 | 1.48749 / 70.1 | element 12 |
| 22 | -35.268 | 0.2 | air |  |
| 23 | 80.076 | 5.8 | 1.60342 / 38 | element 13 |
| 24 | -23.995 | 2.46 | air |  |
| 25 | -19.152 | 1.3 | 1.883 / 40.8 | element 14 |
| 26 | -60.514 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.792 | mm | 0.115 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 49.991 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 102.978 | mm | 0.412 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 131.983 | mm | 0.528 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
