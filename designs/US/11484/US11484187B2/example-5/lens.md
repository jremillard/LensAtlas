# Zoom lens, 9 elements, 0.98 to 1.14 mm, f/5.33 to 5.82

- lens: US11484187B2/example-5
- source: US11484187B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 0.98 to 1.14
- f_number: 5.33 to 5.82
- half_field_deg: 36.9
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It has 9
elements with spherical surfaces only. The focal length is 0.98 to 1.14 mm at f/5.33 to 5.82, with a
half field of 36.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d23 |
|---|---|---|---|---|---|---|
| 1 | 0.98 | 5.33 | not given | 0.25 | 0.549 | -0.086228 |
| 2 | 1.14 | 5.82 | 36.9 | 0.527 | 0.272 | -0.365011 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.77066 / 71.8 | element 1 |
| 2 | 0.5874 | 0.552 | air |  |
| 3 | -0.8605 | 0.393 | 2.01169 / 28.1 | element 2 |
| 4 | -1.0217 | 0.06 | air |  |
| 5 | 2.0638 | 0.7 | 1.82017 / 46.4 | element 3 |
| 6 | -0.92 | 0.3 | 1.85504 / 23.6 | element 4 |
| 7 | -1.8345 | d7 | air |  |
| 8 | -3.3916 | 0.459 | 1.88815 / 40.5 | element 5 |
| 9 | infinity | 0 | air |  |
| 10 | infinity | 0.03 | air | stop |
| 11 | 13.6515 | 0.599 | 2.01169 / 28.1 | element 6 |
| 12 | 1.6354 | d12 | air |  |
| 13 | 2.5409 | 0.675 | 1.88815 / 40.5 | element 7 |
| 14 | -7.4142 | 0.1 | air |  |
| 15 | 1.8079 | 0.93 | 1.69979 / 55.3 | element 8 |
| 16 | -1.286 | 0.3 | 2.01169 / 28.1 | element 9 |
| 17 | -13.7738 | 0.1 | air |  |
| 18 | infinity | 0.3 | 1.523 / 65.1 |  |
| 19 | infinity | 0.283 | air |  |
| 20 | infinity | 0.6 | 1.51825 / 64.1 |  |
| 21 | infinity | 0.02 | 1.515 / 64 |  |
| 22 | infinity | 0.5 | 1.6135 / 50.5 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.98 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 1.14 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
