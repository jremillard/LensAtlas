# Zoom lens, 17 elements, 4.01 to 78.14 mm, f/1.66 to 2.89

- lens: US8630045B2/example-7
- source: US8630045B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.01 to 78.14
- f_number: 1.66 to 2.89
- half_field_deg: 40.3 to 2.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements with spherical surfaces only. The focal length is 4.01 to 78.14 mm at f/1.66 to 2.89, with
a half field of 40.3 to 2.3 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d15 | d24 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 4.01 | 1.66 | 40.3 | 0.9 | 41.11 | 10.37 | 5.9 |
| 2 | 78.14 | 2.89 | 2.3 | 39.86 | 2.15 | 10.22 | 6.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -218.552 | 2 | 1.805181 / 25.42 | element 1 |
| 2 | 77.7717 | 6.22 | air |  |
| 3 | 261.9329 | 6.6 | 1.603112 / 60.64 | element 2 |
| 4 | -105.2173 | 0.1 | air |  |
| 5 | 63.9117 | 8.9 | 1.496999 / 81.54 | element 3 |
| 6 | -157.0037 | 0.1 | air |  |
| 7 | 41.8417 | 5.1 | 1.772499 / 49.6 | element 4 |
| 8 | 97.5088 | d8 | air |  |
| 9 | 40.5823 | 0.85 | 1.882997 / 40.76 | element 5 |
| 10 | 7.769 | 4.75 | air |  |
| 11 | -28.0381 | 0.7 | 1.834807 / 42.71 | element 6 |
| 12 | 36.3338 | 0.2 | air |  |
| 13 | 16.6403 | 4.4 | 1.808095 / 22.76 | element 7 |
| 14 | -22.8903 | 0.81 | 1.806098 / 40.92 | element 8 |
| 15 | 99.1765 | d15 | air |  |
| 16 | infinity | 3.5 | air | stop |
| 17 | 54.4593 | 0.86 | 1.48749 / 70.23 | element 9 |
| 18 | 12.6119 | 2.5 | 1.92286 / 20.88 | element 10 |
| 19 | 18.8616 | 2.5 | air |  |
| 20 | 23.6069 | 1 | 1.84666 / 23.78 | element 11 |
| 21 | 13.2882 | 5.51 | 1.603112 / 60.64 | element 12 |
| 22 | -36.8897 | 2.5 | air |  |
| 23 | -13.7914 | 1 | 1.84666 / 23.78 | element 13 |
| 24 | -18.5718 | d24 | air |  |
| 25 | 224.0202 | 3.2 | 1.51633 / 64.14 | element 14 |
| 26 | -25.7384 | 0.1 | air |  |
| 27 | 41.5952 | 3.71 | 1.620411 / 60.29 | element 15 |
| 28 | -23.4827 | 0.8 | 1.84666 / 23.78 | element 16 |
| 29 | -167.1463 | 0.1 | air |  |
| 30 | 42.8057 | 2.6 | 1.603112 / 60.64 | element 17 |
| 31 | 688.1782 | d31 | air |  |
| 32 | infinity | 12.8 | 1.701546 / 41.1 |  |
| 33 | infinity | 3.55 | 1.516798 / 64.2 |  |
| 34 | infinity | 2.22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.01 | mm | 0.016 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 78.14 | mm | 0.313 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
