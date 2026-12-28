# Zoom lens, 14 elements, 71.4 to 294 mm, f/4.68 to 6.45

- lens: US10725272B2/example-3
- source: US10725272B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.68 to 6.45
- half_field_deg: 11.4 to 2.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, imaging apparatus and method for manufacturing variable magnification optical system". It
has 14 elements with spherical surfaces only. The focal length is 71.4 to 294 mm at f/4.68 to 6.45,
with a half field of 11.4 to 2.72 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.68 | 11.4 | 3 | 30.861 | 9.676 | 38.515758 |
| 2 | 105 | 4.76 | 7.64 | 27.909 | 25.246 | 12.274 | 39.115874 |
| 3 | 294 | 6.45 | 2.72 | 54.414 | 2 | 16.047 | 64.511185 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.0462 | 5.776 | 1.5168 / 63.88 | element 1 |
| 2 | -660.6172 | 0.468 | air |  |
| 3 | 127.3802 | 1.5 | 1.62004 / 36.4 | element 2 |
| 4 | 39.1726 | 7.903 | 1.5168 / 63.88 | element 3 |
| 5 | 338.5447 | d5 | air |  |
| 6 | -132.1891 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 19.2602 | 4.667 | 1.80518 / 25.45 | element 5 |
| 8 | 76.0183 | 2.071 | air |  |
| 9 | -54.4201 | 1 | 1.801 / 34.92 | element 6 |
| 10 | 119.203 | d10 | air |  |
| 11 | 101.6158 | 3.707 | 1.5168 / 63.88 | element 7 |
| 12 | -48.1136 | d12 | air |  |
| 13 | 32.8274 | 5.339 | 1.48749 / 70.31 | element 8 |
| 14 | -36.1413 | 1 | 1.80518 / 25.45 | element 9 |
| 15 | -208.8127 | 1.719 | air |  |
| 16 | infinity | 20.897 | air | stop |
| 17 | -111.8106 | 3.901 | 1.66755 / 41.87 | element 10 |
| 18 | -18.5066 | 1 | 1.58913 / 61.22 | element 11 |
| 19 | 35.2076 | 2 | air |  |
| 20 | 26.2172 | 5 | 1.48749 / 70.31 | element 12 |
| 21 | -44.8232 | 10.387 | air |  |
| 22 | -18.559 | 1 | 1.7725 / 49.62 | element 13 |
| 23 | 39.9065 | 4.006 | 1.60342 / 38.03 | element 14 |
| 24 | -29.6411 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.52 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.4 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.12 | mm | 0.156 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.64 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.52 | mm | 0.258 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.72 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
