# Zoom lens, 14 elements, 15.45 to 43.65 mm, f/2.9

- lens: US9784950B2/table-10
- source: US9784950B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 43.65
- f_number: 2.9
- half_field_deg: 17.7 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system and electronic imaging
apparatus using the same". It has 14 elements with spherical surfaces only. The focal length is
15.45 to 43.65 mm at f/2.9, with a half field of 17.7 to 6.1 degrees. The table gives 3 positions.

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
| 1 | 15.45 | 2.9 | 17.7 | 2.5 | 8.22 | 7.69 | 2.752961 |
| 2 | 26 | 2.9 | 10.4 | 10.57 | 5.81 | 2.03 | 2.754657 |
| 3 | 43.65 | 2.9 | 6.1 | 15.57 | 1.6 | 1.25 | 2.751736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.763 | 1.2 | 1.8081 / 22.8 | element 1 |
| 2 | 25.198 | 4.2 | 1.497 / 81.6 | element 2 |
| 3 | 353.696 | 4.01 | air |  |
| 4 | 24.078 | 3.3 | 1.48749 / 70.2 | element 3 |
| 5 | 228.251 | d5 | air |  |
| 6 | -135.163 | 0.9 | 1.72916 / 54.7 | element 4 |
| 7 | 17.044 | 1.05 | air |  |
| 8 | -22.735 | 1 | 1.72916 / 54.7 | element 5 |
| 9 | 12.022 | 0.99 | air |  |
| 10 | 12.871 | 2.2 | 1.84666 / 23.8 | element 6 |
| 11 | 72.878 | 0.9 | 1.72916 / 54.7 | element 7 |
| 12 | 22.207 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 44.133 | 2.5 | 1.60311 / 60.7 | element 8 |
| 15 | -9.565 | 0.9 | 1.85026 / 32.3 | element 9 |
| 16 | -18.402 | d16 | air |  |
| 17 | 9.641 | 2.1 | 1.618 / 63.4 | element 10 |
| 18 | -131.855 | 0.1 | air |  |
| 19 | 16.114 | 3.11 | 1.43875 / 95 | element 11 |
| 20 | -16.498 | 1 | 1.816 / 46.6 | element 12 |
| 21 | 10.994 | 3.41 | air |  |
| 22 | 17.765 | 3.5 | 1.6968 / 55.5 | element 13 |
| 23 | -21.194 | 0.99 | air |  |
| 24 | -8.164 | 0.95 | 1.834 / 37.2 | element 14 |
| 25 | -16.837 | 7.57 | air |  |
| 26 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.75 | mm | 0.011 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.7 deg, position 1 | 4.7 | mm | 0.094 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.75 | mm | 0.013 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.4 deg, position 2 | 4.7 | mm | 0.094 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 43.65 | mm | 0.175 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.75 | mm | 0.0218 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.1 deg, position 3 | 4.7 | mm | 0.094 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
