# Zoom lens, 15 elements, 28.7 to 83 mm, f/4.1

- lens: US4516839A/example-4
- source: US4516839A
- example: Example 4, in text.md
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
| 1 | 28.7 | 4.1 | not given | 57.136 | 3 | 9.5 | 37.676515 |
| 2 | 50 | 4.1 | not given | 20.802 | 6.221 | 6.56 | 48.774785 |
| 3 | 83 | 4.1 | not given | 1 | 11.479 | 1.5 | 62.671533 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1113.671 | 4 | 1.5168 / 64.12 | element 1 |
| 2 | -256.95 | 0.15 | air |  |
| 3 | 254.511 | 2.5 | 1.8075 / 35.45 | element 2 |
| 4 | 31.529 | 9.2 | air |  |
| 5 | -402.311 | 2.1 | 1.5168 / 64.12 | element 3 |
| 6 | 34.81 | 6 | 1.80518 / 25.43 | element 4 |
| 7 | 105.93 | d7 | air |  |
| 8 | 86.466 | 1.5 | 1.75 / 25.14 | element 5 |
| 9 | 33.407 | 6.5 | 1.7725 / 49.77 | element 6 |
| 10 | -41.419 | 1.5 | 1.80518 / 25.43 | element 7 |
| 11 | -76.708 | 0.15 | air |  |
| 12 | 26.69 | 4 | 1.67 / 57.07 | element 8 |
| 13 | 74.115 | d13 | air |  |
| 14 | 408.916 | 3 | 1.80518 / 25.43 | element 9 |
| 15 | -43.388 | 1.2 | 1.6968 / 55.43 | element 10 |
| 16 | 46.721 | 1.797 | air |  |
| 17 | -70.031 | 1.3 | 1.60311 / 60.74 | element 11 |
| 18 | 95.768 | d18 | air |  |
| 19 | 189.882 | 1.2 | 1.8075 / 35.45 | element 12 |
| 20 | 17.866 | 4.3 | 1.60311 / 60.74 | element 13 |
| 21 | -38.98 | 0.14 | air |  |
| 22 | 249.057 | 6 | 1.67 / 57.07 | element 14 |
| 23 | -16.731 | 1.5 | 1.7425 / 52.51 | element 15 |
| 24 | -294.053 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that the iris is at the third lens group.
- Field: the text gives a full angle of up to about 76 degrees for the lenses of this invention, not
  for this table.
