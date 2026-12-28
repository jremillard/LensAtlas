# Zoom lens, 14 elements, 71.4 to 294 mm, f/4.17 to 6.38

- lens: US10725272B2/example-1
- source: US10725272B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.17 to 6.38
- half_field_deg: 11.42 to 2.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, imaging apparatus and method for manufacturing variable magnification optical system". It
has 14 elements with spherical surfaces only. The focal length is 71.4 to 294 mm at f/4.17 to 6.38,
with a half field of 11.42 to 2.74 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.17 | 11.42 | 3.555 | 26.61 | 12.316 | 38.517015 |
| 2 | 105 | 4.18 | 7.65 | 24.79 | 21.614 | 13.381 | 38.531828 |
| 3 | 294 | 6.38 | 2.74 | 43.361 | 2 | 14.933 | 73.706039 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.3688 | 6.972 | 1.5168 / 63.88 | element 1 |
| 2 | -604.5951 | 0.499 | air |  |
| 3 | 88.4675 | 1.5 | 1.62004 / 36.4 | element 2 |
| 4 | 32.5526 | 8.844 | 1.5168 / 63.88 | element 3 |
| 5 | 149.4554 | d5 | air |  |
| 6 | -453.8182 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 18.7304 | 3.761 | 1.80518 / 25.45 | element 5 |
| 8 | 40.0562 | 3.501 | air |  |
| 9 | -33.7169 | 1 | 1.6968 / 55.52 | element 6 |
| 10 | 3769.5898 | d10 | air |  |
| 11 | 91.762 | 4.268 | 1.5168 / 63.88 | element 7 |
| 12 | -46.5887 | d12 | air |  |
| 13 | 54.6217 | 5.361 | 1.48749 / 70.31 | element 8 |
| 14 | -31.8367 | 1 | 1.85026 / 32.35 | element 9 |
| 15 | 829.9126 | 0.2 | air |  |
| 16 | 34.8197 | 4.124 | 1.48749 / 70.31 | element 10 |
| 17 | -190.488 | 1.633 | air |  |
| 18 | infinity | 27.478 | air | stop |
| 19 | 316.7035 | 2.575 | 1.80518 / 25.45 | element 11 |
| 20 | -37.0122 | 1 | 1.744 / 44.81 | element 12 |
| 21 | 28.1012 | 3.267 | air |  |
| 22 | 27.638 | 3.921 | 1.54814 / 45.79 | element 13 |
| 23 | -54.2282 | 2.418 | air |  |
| 24 | -22.464 | 1 | 1.7725 / 49.62 | element 14 |
| 25 | -55.2971 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.52 | mm | 0.154 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.42 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.53 | mm | 0.154 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.71 | mm | 0.295 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
