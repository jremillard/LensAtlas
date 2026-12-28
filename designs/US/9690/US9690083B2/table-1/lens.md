# Zoom lens, 14 elements, 15.45 to 44.1 mm, f/2.8 to 2.9

- lens: US9690083B2/table-1
- source: US9690083B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 44.1
- f_number: 2.8 to 2.9
- half_field_deg: 17.5 to 5.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system and electronic imaging
apparatus using the same". It has 14 elements with spherical surfaces only. The focal length is
15.45 to 44.1 mm at f/2.8 to 2.9, with a half field of 17.5 to 5.9 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d16 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 2.8 | 17.5 | 2.5 | 8.85 | 4.7 | 2.711804 |
| 2 | 26 | 2.9 | 10.2 | 8.47 | 6.23 | 1.35 | 2.710486 |
| 3 | 44.1 | 2.9 | 5.9 | 12.21 | 1.48 | 2.36 | 2.712427 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.668 | 1.2 | 1.8081 / 22.8 | element 1 |
| 2 | 22.349 | 5 | 1.497 / 81.6 | element 2 |
| 3 | 918.122 | 3.54 | air |  |
| 4 | 21.783 | 3.85 | 1.497 / 81.6 | element 3 |
| 5 | 205.847 | d5 | air |  |
| 6 | -252.348 | 0.9 | 1.816 / 46.6 | element 4 |
| 7 | 13.19 | 0.75 | air |  |
| 8 | 215.787 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 7.859 | 2.45 | 1.84666 / 23.8 | element 6 |
| 10 | 119.798 | 0.9 | air |  |
| 11 | -15.177 | 0.9 | 1.816 / 46.6 | element 7 |
| 12 | 268.441 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 41.749 | 2.6 | 1.62041 / 60.3 | element 8 |
| 15 | -8.616 | 0.9 | 1.85026 / 32.3 | element 9 |
| 16 | -18.303 | d16 | air |  |
| 17 | 11.173 | 2.1 | 1.618 / 63.4 | element 10 |
| 18 | 20.035 | 1.1 | air |  |
| 19 | 9.392 | 3.3 | 1.43875 / 95 | element 11 |
| 20 | 49.987 | 1 | 1.801 / 35 | element 12 |
| 21 | 8.185 | 0.5 | air |  |
| 22 | 13.28 | 2.75 | 1.834 / 37.2 | element 13 |
| 23 | -22.894 | 1.85 | air |  |
| 24 | -9.118 | 1 | 1.74077 / 27.8 | element 14 |
| 25 | -21.41 | 8.65 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.71 | mm | 0.0108 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.5 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.71 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.2 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 44.1 | mm | 0.176 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.71 | mm | 0.0221 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.9 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
