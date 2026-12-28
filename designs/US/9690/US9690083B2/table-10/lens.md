# Zoom lens, 14 elements, 15.45 to 44.3 mm, f/2.9

- lens: US9690083B2/table-10
- source: US9690083B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 44.3
- f_number: 2.9
- half_field_deg: 17.6 to 5.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system and electronic imaging
apparatus using the same". It has 14 elements with spherical surfaces only. The focal length is
15.45 to 44.3 mm at f/2.9, with a half field of 17.6 to 5.9 degrees. The table gives 3 positions.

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
| 1 | 15.45 | 2.9 | 17.6 | 2.5 | 8.62 | 8.69 | 5.634305 |
| 2 | 26 | 2.9 | 10.2 | 10.38 | 7.76 | 1.66 | 5.635782 |
| 3 | 44.3 | 2.9 | 5.9 | 15.92 | 1.37 | 2.52 | 5.628962 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.72 | 1.2 | 1.8081 / 22.8 | element 1 |
| 2 | 24.725 | 5.05 | 1.497 / 81.6 | element 2 |
| 3 | 179.826 | 4.39 | air |  |
| 4 | 28.313 | 3.65 | 1.497 / 81.6 | element 3 |
| 5 | 444.801 | d5 | air |  |
| 6 | -98.737 | 0.9 | 1.816 / 46.6 | element 4 |
| 7 | 18.393 | 1 | air |  |
| 8 | -20.217 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 13.949 | 2.45 | 1.84666 / 23.8 | element 6 |
| 10 | -39.218 | 0.25 | air |  |
| 11 | -37.21 | 0.9 | 1.816 / 46.6 | element 7 |
| 12 | 181.034 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 146.637 | 2.65 | 1.72916 / 54.7 | element 8 |
| 15 | -11.736 | 0.9 | 1.90366 / 31.3 | element 9 |
| 16 | -38.854 | d16 | air |  |
| 17 | 10.93 | 6.15 | 1.64 / 60.1 | element 10 |
| 18 | 1982.179 | 0.55 | air |  |
| 19 | 8.701 | 3.5 | 1.43875 / 95 | element 11 |
| 20 | -14.272 | 1 | 1.79952 / 42.2 | element 12 |
| 21 | 7.865 | 0.5 | air |  |
| 22 | 13.856 | 3.75 | 1.816 / 46.6 | element 13 |
| 23 | -23.057 | 0.75 | air |  |
| 24 | -8.568 | 1 | 1.72916 / 54.7 | element 14 |
| 25 | -19.384 | 5 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.64 | mm | 0.0226 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.6 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.64 | mm | 0.0226 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.2 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 44.3 | mm | 0.177 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.64 | mm | 0.0226 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.9 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
