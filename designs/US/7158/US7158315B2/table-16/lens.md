# Zoom lens, 17 elements, 71.4 to 294 mm, f/4.05 to 5.7

- lens: US7158315B2/table-16
- source: US7158315B2
- example: Table 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.05 to 5.7
- half_field_deg: 11.29 to 2.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/4.05 to 5.7, with a half field of
11.29 to 2.72 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d31 |
|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.05 | 11.285 | 2.49989 | 28.21141 | 53.399919 |
| 2 | 135 | 4.29 | 5.88 | 31.01849 | 18.59271 | 57.308252 |
| 3 | 294 | 5.7 | 2.72 | 43.01129 | 2.50011 | 87.099764 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 340.6588 | 4.2 | 1.51633 / 64.14 | element 1 |
| 2 | -340.659 | 13.43865 | air |  |
| 3 | 65.1639 | 1.8 | 1.784696 / 26.3 | element 2 |
| 4 | 45.8381 | 8.8 | 1.496999 / 81.61 | element 3 |
| 5 | -1308.92 | d5 | air |  |
| 6 | -271.25 | 1.4 | 1.772499 / 49.61 | element 4 |
| 7 | 71.7854 | 1.3 | air |  |
| 8 | -566.934 | 1.4 | 1.772499 / 49.61 | element 5 |
| 9 | 24.4437 | 4.7 | 1.84666 / 23.78 | element 6 |
| 10 | 133.0962 | 3.75 | air |  |
| 11 | -46.0918 | 1.4 | 1.772499 / 49.61 | element 7 |
| 12 | 1927.614 | d12 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | 188.6747 | 3.4 | 1.639999 / 60.09 | element 8 |
| 15 | -72.245 | 0.2 | air |  |
| 16 | 73.7218 | 6 | 1.496999 / 81.61 | element 9 |
| 17 | -38.1983 | 1.4 | 1.800999 / 34.96 | element 10 |
| 18 | -154.661 | 0.2 | air |  |
| 19 | 32.255 | 4.2 | 1.517417 / 52.42 | element 11 |
| 20 | 143.854 | 7.9 | air |  |
| 21 | 333.5741 | 1.3 | 1.84666 / 23.78 | element 12 |
| 22 | 54.3293 | 4.1 | 1.48749 / 70.24 | element 13 |
| 23 | -89.5707 | 10.2 | air |  |
| 24 | 256.9205 | 3.6 | 1.805181 / 25.43 | element 14 |
| 25 | -35.5686 | 1.2 | 1.804398 / 39.59 | element 15 |
| 26 | 35.5686 | 3.4 | air |  |
| 27 | infinity | 3.1 | air |  |
| 28 | 47.0802 | 4 | 1.639799 / 34.47 | element 16 |
| 29 | -96.8946 | 2.4 | air |  |
| 30 | -23.3234 | 1.2 | 1.772499 / 49.61 | element 17 |
| 31 | -42.5579 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
