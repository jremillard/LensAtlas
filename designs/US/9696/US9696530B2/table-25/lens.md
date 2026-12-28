# Zoom lens, 15 elements, 15.3 to 45 mm, f/2.9

- lens: US9696530B2/table-25
- source: US9696530B2
- example: Table 25, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.3 to 45
- f_number: 2.9
- half_field_deg: 18.5 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 15 elements
with spherical surfaces only. The focal length is 15.3 to 45 mm at f/2.9, with a half field of 18.5
to 6.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 15.3 | 2.9 | 18.5 | 1.4 | 14.621 | 3.75 | 0.997218 |
| 2 | 28 | 2.8 | 9.8 | 8.516 | 8.515 | 2.741 | 0.996883 |
| 3 | 45 | 2.9 | 6.1 | 11.329 | 0.951 | 7.492 | 0.997449 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.545 | 1 | 1.79329 / 40 | element 1 |
| 2 | 19.309 | 3.741 | 1.497 / 81.6 | element 2 |
| 3 | 47.301 | 0.2 | air |  |
| 4 | 24.453 | 4.364 | 1.48749 / 70.2 | element 3 |
| 5 | -157.601 | 4 | air |  |
| 6 | 27.032 | 2.472 | 1.497 / 81.6 | element 4 |
| 7 | 183.99 | d7 | air |  |
| 8 | -45.921 | 0.8 | 1.79997 / 45.9 | element 5 |
| 9 | 11.926 | 1.712 | air |  |
| 10 | -22.08 | 0.8 | 1.48749 / 70.2 | element 6 |
| 11 | 12.377 | 1.561 | 1.84666 / 23.8 | element 7 |
| 12 | 65.015 | 0.582 | air |  |
| 13 | -81.903 | 0.75 | 1.72916 / 54.7 | element 8 |
| 14 | -104.252 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 35.215 | 2.511 | 1.65001 / 50 | element 9 |
| 17 | -10.052 | 0.75 | 1.80518 / 25.4 | element 10 |
| 18 | -24.379 | d18 | air |  |
| 19 | 29.59 | 1.216 | 1.7725 / 49.6 | element 11 |
| 20 | 86.693 | 0.25 | air |  |
| 21 | 7.911 | 2.85 | 1.497 / 81.6 | element 12 |
| 22 | 23617.035 | 0.75 | 1.65844 / 50.9 | element 13 |
| 23 | 9.426 | 5.844 | air |  |
| 24 | 26.72 | 1.85 | 1.60562 / 43.7 | element 14 |
| 25 | -11.774 | 1.091 | air |  |
| 26 | -7.533 | 0.8 | 1.801 / 35 | element 15 |
| 27 | -26.898 | 8.2 | air |  |
| 28 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.0612 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 18.5 deg, position 1 | 5 | mm | 0.1 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.8 deg, position 2 | 5 | mm | 0.1 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.1 deg, position 3 | 5 | mm | 0.1 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
