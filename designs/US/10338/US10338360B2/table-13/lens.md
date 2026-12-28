# Zoom lens, 14 elements, 55.918 to 288.865 mm, f/4.5 to 6.6

- lens: US10338360B2/table-13
- source: US10338360B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.918 to 288.865
- f_number: 4.5 to 6.6
- half_field_deg: 14.6 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 55.918 to 288.865 mm at f/4.5 to 6.6, with a half
field of 14.6 to 2.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 55.918 | 4.5 | 14.6 | 14.862 | 33.68 | 8.044 | 3.01 | 51.995941 |
| 2 | 99.787 | 5.15 | 8 | 50.781 | 24.407 | 6.911 | 3.088 | 62.321878 |
| 3 | 288.865 | 6.6 | 2.8 | 89.532 | 3 | 9.036 | 4.823 | 79.876936 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.045 | 5.94 | 1.48749 / 70.24 | element 1 |
| 2 | 3575.886 | 0.15 | air |  |
| 3 | 103.355 | 1.7 | 1.7859 / 44.2 | element 2 |
| 4 | 43.306 | 8.27 | 1.48749 / 70.24 | element 3 |
| 5 | 230.704 | d5 | air |  |
| 6 | -331.517 | 1.2 | 1.7859 / 44.2 | element 4 |
| 7 | 17.191 | 2.96 | 1.84666 / 23.78 | element 5 |
| 8 | 81.364 | 2.101 | air |  |
| 9 | -47.539 | 1.1 | 1.91082 / 35.25 | element 6 |
| 10 | 203.654 | d10 | air |  |
| 11 | 166.532 | 3.22 | 1.72916 / 54.68 | element 7 |
| 12 | -97.847 | 0.4 | air |  |
| 13 | 26.367 | 4.92 | 1.497 / 81.55 | element 8 |
| 14 | -38.149 | 1.2 | 1.8061 / 33.27 | element 9 |
| 15 | 650.959 | 2.7 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 65.122 | 1.1 | 1.8061 / 33.27 | element 10 |
| 18 | 25.718 | 1.242 | air |  |
| 19 | 105.74 | 4.54 | 1.58913 / 61.13 | element 11 |
| 20 | -50.907 | 0.2 | air |  |
| 21 | 24.182 | 3.73 | 1.58313 / 59.37 | element 12 |
| 22 | -485.636 | d22 | air |  |
| 23 | -115.093 | 2.11 | 1.84666 / 23.78 | element 13 |
| 24 | -37.242 | 1.952 | air |  |
| 25 | -33.786 | 1 | 1.755 / 52.32 | element 14 |
| 26 | 31.19 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.918 | mm | 0.224 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52 | mm | 0.208 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.6 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 99.787 | mm | 0.399 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.328 | mm | 0.249 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.0 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 288.865 | mm | 1.16 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 79.875 | mm | 0.32 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
