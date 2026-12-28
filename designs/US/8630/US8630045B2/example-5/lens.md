# Zoom lens, 14 elements, 4.57 to 59.37 mm, f/1.65 to 2.88

- lens: US8630045B2/example-5
- source: US8630045B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.57 to 59.37
- f_number: 1.65 to 2.88
- half_field_deg: 36.5 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements with spherical surfaces only. The focal length is 4.57 to 59.37 mm at f/1.65 to 2.88, with
a half field of 36.5 to 3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 4.57 | 1.65 | 36.5 | 0.85 | 37.81 | 18.61 | 6.44 |
| 2 | 59.37 | 2.88 | 3 | 35.75 | 2.91 | 19.26 | 5.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 565.9071 | 2.5 | 1.805181 / 25.42 | element 1 |
| 2 | 53.046 | 4 | air |  |
| 3 | 217.0424 | 4.4 | 1.48749 / 70.23 | element 2 |
| 4 | -149.5713 | 0.1 | air |  |
| 5 | 55.9118 | 6.5 | 1.48749 / 70.23 | element 3 |
| 6 | -260.7301 | 0.1 | air |  |
| 7 | 41.6781 | 5.4 | 1.712995 / 53.87 | element 4 |
| 8 | 386.3808 | d8 | air |  |
| 9 | 121.0378 | 0.7 | 1.834807 / 42.71 | element 5 |
| 10 | 8.9474 | 4.3 | air |  |
| 11 | -36.1415 | 0.7 | 1.785896 / 44.2 | element 6 |
| 12 | 27.9279 | 0.15 | air |  |
| 13 | 16.3671 | 3.6 | 1.805181 / 25.42 | element 7 |
| 14 | -28.5563 | 0.71 | 1.785896 / 44.2 | element 8 |
| 15 | 150.653 | d15 | air |  |
| 16 | infinity | 3.2 | air | stop |
| 17 | 123.5123 | 1.7 | 1.84666 / 23.78 | element 9 |
| 18 | -53.8546 | 2.24 | air |  |
| 19 | -17.2584 | 0.7 | 1.903658 / 31.32 | element 10 |
| 20 | -24.3648 | d20 | air |  |
| 21 | 511.6306 | 3 | 1.603112 / 60.64 | element 11 |
| 22 | -22.4037 | 0.1 | air |  |
| 23 | 35.371 | 4.41 | 1.48749 / 70.23 | element 12 |
| 24 | -20.6691 | 0.75 | 1.84666 / 23.78 | element 13 |
| 25 | 539.7431 | 0.1 | air |  |
| 26 | 24.0122 | 3.5 | 1.712995 / 53.87 | element 14 |
| 27 | 399.554 | d27 | air |  |
| 28 | infinity | 12.8 | 1.701546 / 41.1 |  |
| 29 | infinity | 3.55 | 1.516798 / 64.2 |  |
| 30 | infinity | 2.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.57 | mm | 0.0183 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 59.37 | mm | 0.237 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
