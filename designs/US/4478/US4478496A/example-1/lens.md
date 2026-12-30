# Tele zoom with fixed rear part, 103 to 194.7 mm, F/4.5, example 1

- lens: US4478496A/example-1
- source: US4478496A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 194.7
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 103 | 4.5 | 12 | 1.51 | 19.37 | 50.087545 |
| 2 | 150.3 | 4.5 | not given | 28.03 | 10.35 | 50.090921 |
| 3 | 194.7 | 4.5 | 6 | 41.22 | 1.87 | 50.089808 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.59 | 2.1 | 1.80518 / 25.4 | element 1 |
| 2 | 56.29 | 6.5 | 1.62606 / 39.2 | element 2 |
| 3 | 393.07 | 0.15 | air |  |
| 4 | 107.1 | 4 | 1.51633 / 64.1 | element 3 |
| 5 | -299.45 | d5 | air |  |
| 6 | 238.52 | 1.8 | 1.60311 / 60.7 | element 4 |
| 7 | 52.34 | 3.8 | air |  |
| 8 | -54.99 | 1.8 | 1.6968 / 55.5 | element 5 |
| 9 | 35.61 | 4 | 1.80518 / 25.4 | element 6 |
| 10 | 153.44 | d10 | air |  |
| 11 | 51.17 | 7 | 1.56873 / 63.1 | element 7 |
| 12 | -56.24 | 0.15 | air |  |
| 13 | 56.1 | 4 | 1.6968 / 55.5 | element 8 |
| 14 | -2639.45 | 1.3 | air |  |
| 15 | -66.71 | 1.8 | 1.84666 / 23.9 | element 9 |
| 16 | 527.59 | 2 | air |  |
| 17 | infinity | 57.9 | air | stop |
| 18 | -22.68 | 1.6 | 1.57135 / 53 | element 10 |
| 19 | -68.45 | 0.15 | air |  |
| 20 | -339.24 | 4.98 | 1.744 / 44.7 | element 11 |
| 21 | -46.87 | d21 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | table |
| f_2 | focal length | position 2 | 150.3 | mm | 0.601 | printed | table |
| f_3 | focal length | position 3 | 194.7 | mm | 0.779 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
