# Zoom lens, 14 elements, 56.5 to 291.179 mm, f/4.6 to 6.52

- lens: US10338360B2/table-7
- source: US10338360B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.5 to 291.179
- f_number: 4.6 to 6.52
- half_field_deg: 14.5 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 56.5 to 291.179 mm at f/4.6 to 6.52, with a half
field of 14.5 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 56.5 | 4.6 | 14.5 | 2.392 | 42.965 | 4.397 | 52.004558 |
| 2 | 131.898 | 5.08 | 6 | 47.975 | 22.371 | 5.489 | 57.717498 |
| 3 | 291.179 | 6.52 | 2.8 | 67.624 | 3 | 3.3 | 81.935203 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.874 | 5.94 | 1.51633 / 64.14 | element 1 |
| 2 | 875.746 | 0.15 | air |  |
| 3 | 101.587 | 1.7 | 1.79952 / 42.22 | element 2 |
| 4 | 39.902 | 8.27 | 1.48749 / 70.24 | element 3 |
| 5 | 482.084 | d5 | air |  |
| 6 | -439.858 | 1.2 | 1.79952 / 42.22 | element 4 |
| 7 | 20.096 | 2.96 | 1.84666 / 23.78 | element 5 |
| 8 | 68.596 | 2.101 | air |  |
| 9 | -50.048 | 1.1 | 1.804 / 46.58 | element 6 |
| 10 | 970.828 | d10 | air |  |
| 11 | 62.983 | 3.22 | 1.72916 / 54.68 | element 7 |
| 12 | -477.061 | 0.2 | air |  |
| 13 | 29.663 | 4.92 | 1.497 / 81.55 | element 8 |
| 14 | -56.142 | 1.2 | 1.8061 / 33.27 | element 9 |
| 15 | 135.791 | 2.7 | air |  |
| 16 | infinity | 10.22 | air | stop |
| 17 | 59.144 | 1.1 | 1.8061 / 33.27 | element 10 |
| 18 | 25.469 | 1.242 | air |  |
| 19 | 112.437 | 4.54 | 1.58913 / 61.13 | element 11 |
| 20 | -61.662 | 0.2 | air |  |
| 21 | 24.18 | 3.73 | 1.58313 / 59.37 | element 12 |
| 22 | 338.379 | d22 | air |  |
| 23 | -376.821 | 2.11 | 1.78472 / 25.68 | element 13 |
| 24 | -38.842 | 1.993 | air |  |
| 25 | -34.136 | 1 | 1.7725 / 49.6 | element 14 |
| 26 | 32.904 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.5 | mm | 0.226 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52 | mm | 0.208 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.5 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 131.898 | mm | 0.528 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.715 | mm | 0.231 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.0 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 291.179 | mm | 1.16 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.923 | mm | 0.328 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
