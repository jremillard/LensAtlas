# Zoom lens, 16 elements, 72.1 to 292 mm, f/4.68 to 5.88

- lens: US11175485B2/example-9
- source: US11175485B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.68 to 5.88
- half_field_deg: 16.74 to 4.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus, imaging
apparatus and method for manufacturing the zoom optical system". It has 16 elements with spherical
surfaces only. The focal length is 72.1 to 292 mm at f/4.68 to 5.88, with a half field of 16.74 to
4.13 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d21 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.68 | 16.74 | 2 | 45.487 | 2 | 21.171 | 38.317866 |
| 2 | 99.9 | 4.85 | 11.93 | 26.074 | 35.318 | 3.315 | 19.856 | 41.051875 |
| 3 | 292 | 5.88 | 4.13 | 74.834 | 2 | 2.845 | 20.326 | 60.315798 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 494.4763 | 3.486 | 1.48749 / 70.31 | element 1 |
| 2 | -654.72 | 0.2 | air |  |
| 3 | 104.3848 | 1.7 | 1.62004 / 36.4 | element 2 |
| 4 | 60.0944 | 8.673 | 1.497 / 81.73 | element 3 |
| 5 | -2277.9468 | d5 | air |  |
| 6 | 131.3496 | 1.3 | 1.804 / 46.6 | element 4 |
| 7 | 35.6812 | 7.9 | air |  |
| 8 | 36.7192 | 2.871 | 1.68893 / 31.16 | element 5 |
| 9 | 62.4101 | 4.726 | air |  |
| 10 | -66.4912 | 1 | 1.7 / 48.11 | element 6 |
| 11 | 36.3174 | 3.414 | 1.80518 / 25.45 | element 7 |
| 12 | 127.2974 | d12 | air |  |
| 13 | 90.0733 | 3.862 | 1.804 / 46.6 | element 8 |
| 14 | -78.6804 | 0.2 | air |  |
| 15 | 33.8033 | 5.583 | 1.497 / 81.73 | element 9 |
| 16 | -57.6791 | 1.2 | 1.85026 / 32.35 | element 10 |
| 17 | 101.7237 | 1.726 | air |  |
| 18 | infinity | 19.598 | air | stop |
| 19 | 49.9975 | 1.2 | 1.85026 / 32.35 | element 11 |
| 20 | 20.1023 | 4.713 | 1.54814 / 45.79 | element 12 |
| 21 | -72.4003 | d21 | air |  |
| 22 | -158.447 | 2.458 | 1.71736 / 29.57 | element 13 |
| 23 | -37.7406 | 1.732 | air |  |
| 24 | -39.9149 | 1 | 1.7725 / 49.62 | element 14 |
| 25 | 43.7406 | d25 | air |  |
| 26 | -22.3495 | 1.3 | 1.6968 / 55.52 | element 15 |
| 27 | -32.8093 | 0.2 | air |  |
| 28 | 139.7659 | 3.301 | 1.8061 / 40.97 | element 16 |
| 29 | -141.5832 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.32 | mm | 0.153 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.74 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 99.9 | mm | 0.4 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.06 | mm | 0.164 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.93 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.32 | mm | 0.241 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.13 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
