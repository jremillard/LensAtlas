# Zoom lens, 14 elements, 1 to 5.56 mm, f/1.6 to 2.4

- lens: US4846563A/example-4
- source: US4846563A
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 5.56
- f_number: 1.6 to 2.4
- half_field_deg: 23.8 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens of large aperture ratio".
It has 14 elements with spherical surfaces only. The focal length is 1 to 5.56 mm at f/1.6 to 2.4,
with a half field of 23.8 to 4.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 23.8 | 0.0885 | 1.5393 | 0.2326 | 1.145887 |
| 2 | 5.56 | 2.4 | 4.5 | 1.5088 | 0.2583 | 0.0933 | 1.145752 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9254 | 0.1102 | 1.80518 / 25.4 | element 1 |
| 2 | 2.3897 | 0.4934 | 1.51633 / 64.1 | element 2 |
| 3 | -10.2094 | 0.0118 | air |  |
| 4 | 2.1229 | 0.362 | 1.60311 / 60.7 | element 3 |
| 5 | 11.9548 | d5 | air |  |
| 6 | 5.5715 | 0.063 | 1.6968 / 5.5 | element 4 |
| 7 | 0.9186 | 0.2718 | air |  |
| 8 | -1.1836 | 0.063 | 1.6968 / 55.5 | element 5 |
| 9 | 1.1841 | 0.2282 | 1.84666 / 23.9 | element 6 |
| 10 | 10.6858 | d10 | air |  |
| 11 | -2.1737 | 0.0787 | 1.713 / 53.8 | element 7 |
| 12 | -40.2737 | d12 | air |  |
| 13 | 9.2196 | 0.3541 | 1.6968 / 55.5 | element 8 |
| 14 | -1.7134 | 0.0787 | air |  |
| 15 | infinity | 0.1479 | air | stop |
| 16 | 3.4482 | 0.2675 | 1.51633 / 64.1 | element 9 |
| 17 | -5.6826 | 0.1841 | air |  |
| 18 | -1.5079 | 0.0866 | 1.84666 / 23.9 | element 10 |
| 19 | -2.8542 | 0.0118 | air |  |
| 20 | 1.5567 | 0.362 | 1.60311 / 60.7 | element 11 |
| 21 | -43.2099 | 0.6372 | air |  |
| 22 | -5.5552 | 0.063 | 1.834 / 37.2 | element 12 |
| 23 | 1.3759 | 0.1036 | air |  |
| 24 | 4.4717 | 0.3305 | 1.51633 / 64.1 | element 13 |
| 25 | -1.3545 | 0.0118 | air |  |
| 26 | 2.0246 | 0.2203 | 1.51742 / 52.4 | element 14 |
| 27 | infinity | 0.3148 | air |  |
| 28 | infinity | 0.3148 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 5.56 | mm | 0.0222 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the Abbe number of surface 6 as 5.5. Surface 8 has the same index and 55.5, so
  this is probably a misprint.
