# Zoom lens, 8 elements, 142.1 to 195.04 mm, f/5.6

- lens: US5666232A/table-3
- source: US5666232A
- example: Table 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 142.1 to 195.04
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co. Ltd. from the patent "Three-group zoom lens". It has 8
elements with spherical surfaces only. The focal length is 142.1 to 195.04 mm at f/5.6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 |
|---|---|---|---|---|---|---|
| 1 | 142.1 | 5.6 | not given | 41.31 | 3 | 158.101507 |
| 2 | 166.48 | 5.6 | not given | 19.45 | 8.14 | 158.094233 |
| 3 | 195.04 | 5.6 | not given | 0.78 | 14.16 | 158.108761 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.501 | 1.8 | 1.49 / 56.88 | element 1 |
| 2 | 56.408 | 20.03 | air |  |
| 3 | -143.662 | 1.8 | 1.73421 / 54.58 | element 2 |
| 4 | 745.351 | 0.2 | air |  |
| 5 | 195.997 | 4.95 | 1.805 / 33.82 | element 3 |
| 6 | 477.592 | d6 | air |  |
| 7 | 101.692 | 8.23 | 1.75398 / 52.6 | element 4 |
| 8 | -510.424 | 16.08 | air |  |
| 9 | 109.274 | 6.74 | 1.7434 / 53.66 | element 5 |
| 10 | -96.595 | 0.2 | air |  |
| 11 | -91.329 | 4.7 | 1.805 / 24.75 | element 6 |
| 12 | -439.381 | d12 | air |  |
| 13 | infinity | 3 | air | stop |
| 14 | -64.342 | 1.8 | 1.70618 / 45.55 | element 7 |
| 15 | 109.036 | 5.53 | air |  |
| 16 | -112.221 | 5.33 | 1.805 / 45.53 | element 8 |
| 17 | -48.005 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 142.1 | mm | 0.568 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 166.48 | mm | 0.666 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 195.04 | mm | 0.78 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it in the third lens group; it is the plane surface in air.
