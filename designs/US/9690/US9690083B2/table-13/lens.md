# Zoom lens, 14 elements, 15.45 to 44 mm, f/2.9 to 3

- lens: US9690083B2/table-13
- source: US9690083B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 44
- f_number: 2.9 to 3
- half_field_deg: 17.5 to 5.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system and electronic imaging
apparatus using the same". It has 14 elements with spherical surfaces only. The focal length is
15.45 to 44 mm at f/2.9 to 3, with a half field of 17.5 to 5.9 degrees. The table gives 3 positions.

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
| 1 | 15.45 | 2.9 | 17.5 | 2.6 | 7.3 | 6.83 | 4.902166 |
| 2 | 26 | 3 | 10.2 | 9.43 | 5.38 | 1.92 | 4.904255 |
| 3 | 44 | 3 | 5.9 | 13.89 | 1.57 | 1.27 | 4.899972 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.338 | 1.2 | 1.8081 / 22.8 | element 1 |
| 2 | 24.99 | 6.4 | 1.497 / 81.6 | element 2 |
| 3 | 690.628 | 3.85 | air |  |
| 4 | 23.872 | 3.9 | 1.497 / 81.6 | element 3 |
| 5 | 262.419 | d5 | air |  |
| 6 | -238.384 | 0.9 | 1.816 / 46.6 | element 4 |
| 7 | 16.865 | 0.65 | air |  |
| 8 | -398.851 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 7.67 | 2.45 | 1.84666 / 23.8 | element 6 |
| 10 | 93.036 | 0.65 | air |  |
| 11 | -17.081 | 0.9 | 1.816 / 46.6 | element 7 |
| 12 | 54.165 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 53.348 | 2.6 | 1.6516 / 58.5 | element 8 |
| 15 | -9.54 | 0.9 | 1.90366 / 31.3 | element 9 |
| 16 | -18.782 | d16 | air |  |
| 17 | 11.929 | 3.7 | 1.603 / 65.5 | element 10 |
| 18 | 24.914 | 0.25 | air |  |
| 19 | 9.037 | 3.5 | 1.497 / 81.6 | element 11 |
| 20 | 69.302 | 1 | 1.8061 / 33.3 | element 12 |
| 21 | 7.737 | 0.55 | air |  |
| 22 | 13.341 | 3.1 | 1.83481 / 42.7 | element 13 |
| 23 | -20.699 | 1 | air |  |
| 24 | -9.383 | 1.45 | 1.762 / 40.1 | element 14 |
| 25 | -21.077 | 7 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.9 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.5 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.9 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.2 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 44 | mm | 0.176 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.9 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.9 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
