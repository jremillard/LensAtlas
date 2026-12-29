# Zoom lens, 7 elements, 100 to 150 mm, f/5 to 5.6

- lens: US4652091A/example-4
- source: US4652091A
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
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
distance". It has 7 elements with spherical surfaces only. The focal length is 100 to 150 mm at f/5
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

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 100 | 5 | 12.2 | 5.05 | 4.31 | 54.764918 |
| 2 | 150 | 5.6 | 8.2 | 14.62 | 38.16 | 20.946457 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.31 | 6.88 | 1.713 / 53.8 | element 1 |
| 2 | 2581.29 | 16.82 | air |  |
| 3 | -41.51 | 0.95 | 1.68893 / 31.1 | element 2 |
| 4 | 70.08 | 0.28 | air |  |
| 5 | 113.59 | 2.4 | 1.744 / 44.7 | element 3 |
| 6 | -50.05 | d6 | air |  |
| 7 | 56.72 | 1.34 | 1.76182 / 26.6 | element 4 |
| 8 | 25.75 | 4.89 | air |  |
| 9 | -50.15 | 3.77 | 1.84666 / 23.9 | element 5 |
| 10 | -51.57 | d10 | air |  |
| 11 | -25.6 | 3.816 | 1.713 / 53.8 | element 6 |
| 12 | -32.41 | 11.297 | air |  |
| 13 | 235.78 | 11.25 | 1.834 / 37.2 | element 7 |
| 14 | -65.41 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says only that it is fixed, in or next to the second lens unit.
