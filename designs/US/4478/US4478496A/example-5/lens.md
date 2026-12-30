# Tele zoom with fixed rear part, 103 to 195.3 mm, F/4.5, example 5

- lens: US4478496A/example-5
- source: US4478496A
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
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
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d21 |
|---|---|---|---|---|---|---|
| 1 | 103 | 4.5 | 12 | 1.47 | 14.87 | 53.729495 |
| 2 | 153.3 | 4.5 | not given | 32.53 | 7.81 | 53.746178 |
| 3 | 195.3 | 4.5 | 6 | 46.23 | 1.91 | 53.742166 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.91 | 2.2 | 1.80518 / 25.4 | element 1 |
| 2 | 54.23 | 1.3 | air |  |
| 3 | 56.62 | 7.5 | 1.60738 / 56.8 | element 2 |
| 4 | -305.76 | d4 | air |  |
| 5 | -1042.38 | 1.6 | 1.54771 / 62.9 | element 3 |
| 6 | 56.52 | 3.63 | air |  |
| 7 | -52.77 | 1.6 | 1.67 / 57.4 | element 4 |
| 8 | 36.2 | 3.7 | 1.84666 / 23.9 | element 5 |
| 9 | 105.44 | d9 | air |  |
| 10 | 170.73 | 5 | 1.713 / 53.8 | element 6 |
| 11 | -59.07 | 0.77 | air |  |
| 12 | -85.88 | 1.9 | 1.7552 / 27.5 | element 7 |
| 13 | -137.92 | 0.15 | air |  |
| 14 | 56.1 | 6.7 | 1.58267 / 46.4 | element 8 |
| 15 | -45.28 | 1.8 | 1.84666 / 23.9 | element 9 |
| 16 | -329.48 | 12.2 | air |  |
| 17 | infinity | 44.39 | air | stop |
| 18 | 148.25 | 3.8 | 1.61117 / 55.9 | element 10 |
| 19 | -102.26 | 14.64 | air |  |
| 20 | -39.12 | 2.5 | 1.60729 / 59.4 | element 11 |
| 21 | -160.99 | d21 | air |  |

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

- Misprint corrected: the space 9 at the long end is printed as 2.26 and taken as 1.91. It was
  calculated from the printed focal length 195.3 (with 2.26 it is 192.4), and with it the image
  stays in the same place as in the other two positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
