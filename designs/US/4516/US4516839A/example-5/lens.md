# Zoom lens, 14 elements, 28.7 to 83 mm, f/4.1

- lens: US4516839A/example-5
- source: US4516839A
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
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

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 14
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

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 4.1 | not given | 49.231 | 2 | 17.664 | 38.005116 |
| 2 | 50 | 4.1 | not given | 17.761 | 8.231 | 11.433 | 44.234961 |
| 3 | 83 | 4.1 | not given | 1.5 | 17.164 | 2.5 | 53.169738 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.5168 / 64.12 | element 1 |
| 2 | -354.222 | 0.15 | air |  |
| 3 | 154.099 | 2.5 | 1.8075 / 35.45 | element 2 |
| 4 | 32.955 | 9.2 | air |  |
| 5 | -378.87 | 2.1 | 1.5168 / 64.12 | element 3 |
| 6 | 29.449 | 6 | 1.80518 / 25.43 | element 4 |
| 7 | 59.444 | d7 | air |  |
| 8 | 55.928 | 1.5 | 1.80518 / 25.43 | element 5 |
| 9 | 23.99 | 6.5 | 1.6968 / 55.43 | element 6 |
| 10 | -76.282 | 0.15 | air |  |
| 11 | 30.576 | 3.5 | 1.67 / 57.07 | element 7 |
| 12 | 140.085 | d12 | air |  |
| 13 | -109.277 | 2.5 | 1.80518 / 25.43 | element 8 |
| 14 | -33.822 | 1.2 | 1.6968 / 55.43 | element 9 |
| 15 | 55.8 | 1.76 | air |  |
| 16 | 298.534 | 1.2 | 1.6968 / 55.43 | element 10 |
| 17 | 65.044 | d17 | air |  |
| 18 | 50.887 | 1.2 | 1.8075 / 35.45 | element 11 |
| 19 | 19.53 | 5 | 1.60311 / 60.74 | element 12 |
| 20 | -41.041 | 0.12 | air |  |
| 21 | 42.397 | 4.8 | 1.67 / 57.07 | element 13 |
| 22 | -17.303 | 1.5 | 1.7425 / 52.51 | element 14 |
| 23 | 32.693 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that the iris is at the third lens group.
- Field: the text gives a full angle of up to about 76 degrees for the lenses of this invention, not
  for this table.
