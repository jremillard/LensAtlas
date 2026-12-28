# Zoom lens, 14 elements, 56.5 to 291.184 mm, f/4.6 to 6.59

- lens: US10338360B2/table-16
- source: US10338360B2
- example: Table 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.5 to 291.184
- f_number: 4.6 to 6.59
- half_field_deg: 14.5 to 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 56.5 to 291.184 mm at f/4.6 to 6.59, with a half
field of 14.5 to 2.7 degrees. The table gives 3 positions.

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
| 1 | 56.5 | 4.6 | 14.5 | 6.742 | 35.022 | 15.153 | 3.01 | 52.003831 |
| 2 | 128.147 | 5.6 | 6.2 | 50.696 | 20.601 | 13.435 | 3.022 | 68.138072 |
| 3 | 291.184 | 6.59 | 2.7 | 78.21 | 3 | 16.675 | 3.3 | 82.232172 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.942 | 5.94 | 1.51633 / 64.14 | element 1 |
| 2 | 1665.559 | 0.15 | air |  |
| 3 | 115.444 | 1.7 | 1.7859 / 44.2 | element 2 |
| 4 | 40.603 | 8.27 | 1.48749 / 70.24 | element 3 |
| 5 | 503.028 | d5 | air |  |
| 6 | -232.556 | 1.2 | 1.79952 / 42.22 | element 4 |
| 7 | 18.688 | 2.96 | 1.84666 / 23.78 | element 5 |
| 8 | 65.405 | 2.101 | air |  |
| 9 | -43.08 | 1.1 | 1.804 / 46.58 | element 6 |
| 10 | -930.355 | d10 | air |  |
| 11 | 86.168 | 3.22 | 1.72916 / 54.68 | element 7 |
| 12 | -110.182 | 0.2 | air |  |
| 13 | 30.07 | 4.92 | 1.497 / 81.55 | element 8 |
| 14 | -60.568 | 1.2 | 1.8061 / 33.27 | element 9 |
| 15 | 112.705 | 2.7 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 84.228 | 1.1 | 1.8061 / 33.27 | element 10 |
| 18 | 28.175 | 1.242 | air |  |
| 19 | 60.776 | 4.54 | 1.58913 / 61.13 | element 11 |
| 20 | -58.331 | 0.2 | air |  |
| 21 | 23.84 | 3.73 | 1.58313 / 59.37 | element 12 |
| 22 | 139.574 | d22 | air |  |
| 23 | -162.939 | 2.11 | 1.78472 / 25.68 | element 13 |
| 24 | -43.808 | 1.965 | air |  |
| 25 | -40.87 | 1 | 1.6968 / 55.53 | element 14 |
| 26 | 31.693 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.5 | mm | 0.226 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52 | mm | 0.208 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.5 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 128.147 | mm | 0.513 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 68.127 | mm | 0.273 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.2 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 291.184 | mm | 1.16 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.21 | mm | 0.329 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.7 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
