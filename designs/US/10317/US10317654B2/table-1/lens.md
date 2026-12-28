# Zoom lens, 15 elements, 56.6 to 194 mm, f/4.11 to 5.82

- lens: US10317654B2/table-1
- source: US10317654B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.6 to 194
- f_number: 4.11 to 5.82
- half_field_deg: 14.23 to 4.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and variable magnification optical system manufacturing method". It has 15 elements with
spherical surfaces only. The focal length is 56.6 to 194 mm at f/4.11 to 5.82, with a half field of
14.23 to 4.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 56.6 | 4.11 | 14.23 | 2.595 | 28.666 | 5.674 | 23.644889 |
| 2 | 135 | 5.27 | 5.84 | 24.025 | 9.576 | 12.431 | 39.592992 |
| 3 | 194 | 5.82 | 4.07 | 28.556 | 1.98 | 12.086 | 52.681879 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.1394 | 5.8 | 1.48749 / 70.31 | element 1 |
| 2 | 1133.2099 | 0.1 | air |  |
| 3 | 82.002 | 1.5 | 1.6727 / 32.19 | element 2 |
| 4 | 33.978 | 6.2 | 1.5168 / 63.88 | element 3 |
| 5 | 133.9229 | d5 | air |  |
| 6 | -577.3429 | 1 | 1.7725 / 49.62 | element 4 |
| 7 | 21.5312 | 3.4 | 1.84666 / 23.8 | element 5 |
| 8 | 63.3609 | 3.4167 | air |  |
| 9 | -39.1089 | 1 | 1.62299 / 58.12 | element 6 |
| 10 | 126.2187 | d10 | air |  |
| 11 | 2276.1596 | 3.2242 | 1.603 / 65.44 | element 7 |
| 12 | -37.4736 | d12 | air |  |
| 13 | 23.647 | 3.8 | 1.48749 / 70.31 | element 8 |
| 14 | 161.4472 | 0.1 | air |  |
| 15 | 35.8671 | 4.4658 | 1.49782 / 82.57 | element 9 |
| 16 | -50.2203 | 1.6 | 1.902 / 25.26 | element 10 |
| 17 | 64.6451 | 5.3469 | air |  |
| 18 | infinity | 7.4591 | air | stop |
| 19 | -157.1854 | 2.9 | 1.85026 / 32.35 | element 11 |
| 20 | -14.7113 | 0.9 | 1.795 / 45.31 | element 12 |
| 21 | 35.0299 | 2.2 | air |  |
| 22 | 29.4465 | 1 | 1.8061 / 40.97 | element 13 |
| 23 | 21.3319 | 3.3 | 1.60342 / 38.03 | element 14 |
| 24 | -48.3688 | 11.6956 | air |  |
| 25 | -16.7768 | 1 | 1.744 / 44.81 | element 15 |
| 26 | -31.2907 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.6 | mm | 0.226 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.64 | mm | 0.0946 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.23 deg, position 1 | 14 | mm | 0.28 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.59 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.68 | mm | 0.211 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
