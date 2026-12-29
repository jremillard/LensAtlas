# Zoom lens, 12 elements, 8.68 to 27.19 mm, f/2

- lens: US4859042A/example-10
- source: US4859042A
- example: Example 10, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.68 to 27.19
- f_number: 2
- half_field_deg: 24.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 8.68 to 27.19 mm at f/2, with a half field of 24.75 degrees. The
table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.68 | 2 | 24.75 | 0.5 | 14.68 | 4.85 | 2.5 | 9.451149 |
| 2 | 27.19 | 2 | not given | 11.75 | 3.42 | 6.12 | 1.23 | 9.451888 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.23 | 1.3 | 1.80518 / 25.4 | element 1 |
| 2 | 27.35 | 5.5 | 1.62299 / 58.2 | element 2 |
| 3 | -861.72 | 0.15 | air |  |
| 4 | 22.68 | 4.1 | 1.6968 / 55.5 | element 3 |
| 5 | 84.5 | d5 | air |  |
| 6 | 21.79 | 0.7 | 1.7859 / 44.2 | element 4 |
| 7 | 7.72 | 2.7 | air |  |
| 8 | -13.76 | 0.6 | 1.70154 / 41.2 | element 5 |
| 9 | 9.63 | 2.9 | 1.84666 / 23.9 | element 6 |
| 10 | -167.82 | d10 | air |  |
| 11 | -5.79 | 0.65 | 1.5927 / 35.3 | element 7 |
| 12 | -9.55 | 0.15 | air |  |
| 13 | -15.85 | 1.8 | 1.60311 / 60.7 | element 8 |
| 14 | -10.38 | 1 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | 92.29 | 2.7 | 1.6223 / 53.2 | element 9 |
| 17 | -20.46 | 0.15 | air |  |
| 18 | 14.68 | 2.7 | 1.51742 / 52.4 | element 10 |
| 19 | -170.76 | 0.68 | air |  |
| 20 | 17.06 | 0.7 | 1.84666 / 23.9 | element 11 |
| 21 | 7.69 | d21 | air |  |
| 22 | 12.3 | 2.7 | 1.48749 / 70.2 | element 12 |
| 23 | -19.16 | d23 | air |  |
| 24 | infinity | 5.5 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.68 | mm | 0.0347 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 27.19 | mm | 0.109 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
