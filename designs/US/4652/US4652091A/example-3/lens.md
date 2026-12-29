# Zoom lens, 8 elements, 100 to 150 mm, f/5 to 5.6

- lens: US4652091A/example-3
- source: US4652091A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 150
- f_number: 5 to 5.6
- half_field_deg: 12.2 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens with short back focal
distance". It has 8 elements with spherical surfaces only. The focal length is 100 to 150 mm at f/5
to 5.6, with a half field of 12.2 to 8.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 100 | 5 | 12.2 | 4.76 | 3.55 | 53.056042 |
| 2 | 150 | 5.6 | 8.2 | 14.33 | 37.4 | 19.307324 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.55 | 4.69 | 1.744 / 44.7 | element 1 |
| 2 | 4312.23 | 8.64 | air |  |
| 3 | 33.51 | 6.82 | 1.54771 / 62.9 | element 2 |
| 4 | 414.82 | 0.57 | air |  |
| 5 | -3571.51 | 3.74 | 1.69895 / 30.1 | element 3 |
| 6 | 37.04 | d6 | air |  |
| 7 | 51.98 | 1.23 | 1.76182 / 26.6 | element 4 |
| 8 | 25.81 | 4.71 | air |  |
| 9 | -102.79 | 3.73 | 1.84666 / 23.9 | element 5 |
| 10 | -115.91 | d10 | air |  |
| 11 | -35.38 | 3.76 | 1.54771 / 62.9 | element 6 |
| 12 | -371.36 | 1.76 | air |  |
| 13 | -3124.65 | 6.71 | 1.834 / 37.2 | element 7 |
| 14 | -67.7 | 11.26 | air |  |
| 15 | 151.47 | 10 | 1.713 / 53.8 | element 8 |
| 16 | -87.38 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is fixed, in or next to the second lens unit.
