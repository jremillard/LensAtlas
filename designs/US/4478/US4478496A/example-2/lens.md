# Tele zoom with fixed rear part, 103 to 195.3 mm, F/4.5, example 2

- lens: US4478496A/example-2
- source: US4478496A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 195.3
- f_number: 4.5
- half_field_deg: 12 to 6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for photographic cameras, by Canon. The first two groups move for zooming, the third
group with the stop stands still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d19 |
|---|---|---|---|---|---|---|
| 1 | 103 | 4.5 | 12 | 1.84 | 15.22 | 50.263916 |
| 2 | 153.3 | 4.5 | not given | 32.89 | 8.17 | 50.28267 |
| 3 | 195.3 | 4.5 | 6 | 46.59 | 2.28 | 50.278527 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.61 | 2.2 | 1.80518 / 25.4 | element 1 |
| 2 | 53.77 | 1.3 | air |  |
| 3 | 56.01 | 7.5 | 1.61765 / 55 | element 2 |
| 4 | -297.06 | d4 | air |  |
| 5 | -3005.24 | 1.6 | 1.56873 / 63.1 | element 3 |
| 6 | 58.38 | 3.37 | air |  |
| 7 | -53.26 | 1.6 | 1.6968 / 55.5 | element 4 |
| 8 | 35.1 | 3.7 | 1.84666 / 23.9 | element 5 |
| 9 | 114.59 | d9 | air |  |
| 10 | 143.85 | 4.7 | 1.60311 / 60.7 | element 6 |
| 11 | -67.73 | 0.15 | air |  |
| 12 | 54.42 | 6.7 | 1.56883 / 56.3 | element 7 |
| 13 | -47.86 | 1.8 | 1.84666 / 23.9 | element 8 |
| 14 | -292.17 | 11.5 | air |  |
| 15 | infinity | 42.98 | air | stop |
| 16 | 108.23 | 3.8 | 1.57135 / 53 | element 9 |
| 17 | -113.02 | 14.15 | air |  |
| 18 | -36.31 | 2.5 | 1.60311 / 60.7 | element 10 |
| 19 | -216.81 | d19 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | table |
| f_2 | focal length | position 2 | 153.3 | mm | 0.613 | printed | table |
| f_3 | focal length | position 3 | 195.3 | mm | 0.781 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space 9 at the long end is printed as 2.01 and taken as 2.28. It was
  calculated from the printed focal length 195.3 (with 2.01 it is 197.8), and with it the image
  stays in the same place as in the other two positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
