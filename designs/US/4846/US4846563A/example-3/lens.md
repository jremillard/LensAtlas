# Zoom lens, 14 elements, 1 to 5.56 mm, f/1.6 to 2.4

- lens: US4846563A/example-3
- source: US4846563A
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 5.56
- f_number: 1.6 to 2.4
- half_field_deg: 23.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens of large aperture ratio".
It has 14 elements with spherical surfaces only. The focal length is 1 to 5.56 mm at f/1.6 to 2.4,
with a half field of 23.65 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 23.65 | 0.0918 | 1.5584 | 0.235 | 1.177387 |
| 2 | 5.56 | 2.4 | not given | 1.5297 | 0.2615 | 0.0939 | 1.177562 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9866 | 0.0956 | 1.80518 / 25.4 | element 1 |
| 2 | 2.4194 | 0.5099 | 1.51633 / 64.1 | element 2 |
| 3 | -10.3364 | 0.012 | air |  |
| 4 | 2.1493 | 0.3665 | 1.60311 / 60.7 | element 3 |
| 5 | 12.1034 | d5 | air |  |
| 6 | 5.6408 | 0.0637 | 1.6968 / 55.5 | element 4 |
| 7 | 0.93 | 0.2752 | air |  |
| 8 | -1.1983 | 0.0637 | 1.6968 / 55.5 | element 5 |
| 9 | 1.1988 | 0.231 | 1.84666 / 23.9 | element 6 |
| 10 | 10.8187 | d10 | air |  |
| 11 | -2.2007 | 0.0797 | 1.713 / 53.8 | element 7 |
| 12 | -40.7745 | d12 | air |  |
| 13 | 9.4928 | 0.3585 | 1.6968 / 55.5 | element 8 |
| 14 | -1.7292 | 0.0797 | air |  |
| 15 | infinity | 0.1593 | air | stop |
| 16 | 3.139 | 0.2788 | 1.65844 / 50.9 | element 9 |
| 17 | -7.0677 | 0.1502 | air |  |
| 18 | -1.803 | 0.0876 | 1.84666 / 23.9 | element 10 |
| 19 | -6.3846 | 0.012 | air |  |
| 20 | 1.599 | 0.3027 | 1.56384 / 60.7 | element 11 |
| 21 | 7.3765 | 0.8126 | air |  |
| 22 | 4.2344 | 0.0637 | 1.834 / 37.2 | element 12 |
| 23 | 1.2054 | 0.07 | air |  |
| 24 | 1.7071 | 0.3266 | 1.51823 / 59 | element 13 |
| 25 | -2.353 | 0.012 | air |  |
| 26 | 3.0106 | 0.1434 | 1.51742 / 52.4 | element 14 |
| 27 | -95.6033 | 0.3187 | air |  |
| 28 | infinity | 0.3187 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 5.56 | mm | 0.0222 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the thickness of surface 11 is printed as 0.797 and taken as 0.0797. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
