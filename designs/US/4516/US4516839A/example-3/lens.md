# Zoom lens, 15 elements, 28.7 to 83 mm, f/4.1

- lens: US4516839A/example-3
- source: US4516839A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 83
- f_number: 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 15
elements with spherical surfaces only. The focal length is 28.7 to 83 mm at f/4.1. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 4.1 | not given | 44.395 | 2 | 11.553 | 37.851516 |
| 2 | 50 | 4.1 | not given | 15.837 | 4.806 | 8.747 | 50.658604 |
| 3 | 83 | 4.1 | not given | 1 | 10.553 | 3 | 63.406054 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.239 | 4 | 1.75 / 25.14 | element 1 |
| 2 | -1472.385 | 0.15 | air |  |
| 3 | 126.859 | 2.5 | 1.7725 / 49.77 | element 2 |
| 4 | 31.104 | 8.8 | air |  |
| 5 | -301.349 | 2.1 | 1.7725 / 49.77 | element 3 |
| 6 | 57.641 | 4.5 | 1.80518 / 25.43 | element 4 |
| 7 | 163.111 | d7 | air |  |
| 8 | 89.213 | 4.7 | 1.7725 / 49.77 | element 5 |
| 9 | -41.917 | 1.5 | 1.75 / 25.14 | element 6 |
| 10 | 89.077 | 4.5 | 1.66892 / 45.01 | element 7 |
| 11 | -77.829 | 0.15 | air |  |
| 12 | 25.625 | 3.8 | 1.67 / 57.07 | element 8 |
| 13 | 92.999 | d13 | air |  |
| 14 | 181.053 | 3 | 1.7552 / 27.51 | element 9 |
| 15 | -38.021 | 1.3 | 1.6968 / 55.43 | element 10 |
| 16 | 51.03 | 1.8 | air |  |
| 17 | -59.807 | 1.2 | 1.60311 / 60.74 | element 11 |
| 18 | 43.492 | d18 | air |  |
| 19 | 108.383 | 1.2 | 1.80741 / 31.59 | element 12 |
| 20 | 26.485 | 4.5 | 1.61272 / 58.52 | element 13 |
| 21 | -33.088 | 0.15 | air |  |
| 22 | 41.284 | 6 | 1.67 / 57.07 | element 14 |
| 23 | -15.778 | 1.5 | 1.7425 / 52.51 | element 15 |
| 24 | 54.258 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that the iris is at the third lens group.
- Field: the text gives a full angle of up to about 76 degrees for the lenses of this invention, not
  for this table.
