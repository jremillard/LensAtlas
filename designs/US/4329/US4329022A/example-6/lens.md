# Zoom lens, 10 elements, 100 to 195 mm, f/3.5

- lens: US4329022A/example-6
- source: US4329022A
- example: Example 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 195
- f_number: 3.5
- half_field_deg: 41.1 to 24.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Two group type zoom lens with wide image
angle". It has 10 elements with spherical surfaces only. The focal length is 100 to 195 mm at f/3.5,
with a half field of 41.1 to 24.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d20 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 41.1 | 105.58 | 150.349715 |
| 2 | 141 | 3.5 | not given | 44.64 | 186.980613 |
| 3 | 195 | 3.5 | 24.1 | 3.951 | 234.564774 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 598.981 | 16.421 | 1.60311 / 60.7 | element 1 |
| 2 | 4138.586 | 0.403 | air |  |
| 3 | 271.278 | 9.274 | 1.6968 / 55.5 | element 2 |
| 4 | 83.54 | 34.3 | air |  |
| 5 | 1499.682 | 14.538 | 1.55963 / 61.2 | element 3 |
| 6 | -349.565 | 3.891 | air |  |
| 7 | -425.787 | 7.258 | 1.7725 / 49.6 | element 4 |
| 8 | 128.512 | 16.781 | air |  |
| 9 | 129.962 | 13.784 | 1.7552 / 27.5 | element 5 |
| 10 | 371.853 | d10 | air |  |
| 11 | 191.133 | 12.517 | 1.6968 / 55.5 | element 6 |
| 12 | -494.492 | 8.064 | air |  |
| 13 | 90.5 | 31.428 | 1.65844 / 50.9 | element 7 |
| 14 | 1206.049 | 7.197 | air |  |
| 15 | -224.771 | 12.097 | 1.80518 / 25.4 | element 8 |
| 16 | 82.093 | 13.124 | air |  |
| 17 | -6882.406 | 10.081 | 1.53172 / 48.9 | element 9 |
| 18 | -162.768 | 0.605 | air |  |
| 19 | 2151.097 | 12.097 | 1.53172 / 48.9 | element 10 |
| 20 | -118.965 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 141 | mm | 0.564 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
