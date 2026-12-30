# Zoom lens, 21 elements, 70 to 210 mm, f/4.12

- lens: US7864453B2/table-5
- source: US7864453B2
- example: TABLE-US-00005 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 210
- f_number: 4.12
- half_field_deg: 17.17 to 5.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including optical system". It has 21 elements. The focal length is 70 to 210 mm at f/4.12, with a
half field of 17.17 to 5.88 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 |
|---|---|---|---|---|---|---|
| 1 | 70 | 4.12 | 17.17 | 2 | 43.2 | 12.19 |
| 2 | 105 | 4.12 | 11.64 | 23.39 | 32.5 | 1.5 |
| 3 | 210 | 4.12 | 5.88 | 44.7 | 0.5 | 12.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.405 | 2.5 | 1.84666 / 23.9 | element 1 |
| 2 | 97.124 | 9.09 | 1.49700 / 81.5 | element 2 |
| 3 | -412.287 | 0.15 | air |  |
| 4 | 75.503 | 8.11 | 1.48749 / 70.2 | element 3 |
| 5 | 790.066 | d5 | air |  |
| 6 | 526.172 | 2 | 1.88300 / 40.8 | element 4 |
| 7 | 50.309 | 5.36 | air |  |
| 8 | -85.443 | 1.5 | 1.88300 / 40.8 | element 5 |
| 9 | 69.148 | 4.03 | 1.92286 / 18.9 | element 6 |
| 10 | -162.029 | 1.79 | air |  |
| 11 | -51.570 | 1.5 | 1.88300 / 40.8 | element 7 |
| 12 | -81.999 | d12 | air |  |
| 13 | 73.186 | 1.5 | 1.80610 / 33.3 | element 8 |
| 14 | 34.778 | 5.81 | 1.62299 / 58.2 | element 9 |
| 15 | -183.955 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 54.358 | 3.25 | 1.77250 / 49.6 | element 10 |
| 18 | 118.994 | 0.15 | air |  |
| 19 | 22.857 | 5.06 | 1.57099 / 50.8 | element 11 |
| 20 | 43.696 | 2.33 | air |  |
| 21 | 22.586 | 1.5 | 1.84666 / 23.9 | element 12 |
| 22 | 15.362 | 0.68 | 1.63555 / 22.7 | element 13 |
| 23 | 16.305 | 13.7 | air |  |
| 24 | 30.872 | 5.74 | 1.48749 / 70.2 | element 14 |
| 25 | -39.183 | 1.7 | 1.80610 / 33.3 | element 15 |
| 26 | -121.000 | 3 | air |  |
| 27 | 65.604 | 1.5 | 1.83400 / 37.2 | element 16 |
| 28 | 21.392 | 4.52 | air |  |
| 29 | -20.577 | 1.5 | 1.77250 / 49.6 | element 17 |
| 30 | 152.481 | 0.15 | air |  |
| 31 | 94.197 | 4.21 | 1.48749 / 70.2 | element 18 |
| 32 | -45.861 | 1.29 | 1.63555 / 22.7 | element 19 |
| 33 | -27.903 | 6.8 | air |  |
| 34 | 67.926 | 0.5 | 1.62524 / 25.2 | element 20 |
| 35 | 37.881 | 7.65 | 1.62588 / 35.7 | element 21 |
| 36 | -103.043 | 43.05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.05 | mm | 0.0754 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.05 | mm | 0.0729 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.64 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 210 | mm | 0.84 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.05 | mm | 0.105 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
