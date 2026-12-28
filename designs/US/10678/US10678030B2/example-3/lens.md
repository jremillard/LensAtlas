# Zoom lens, 15 elements, 68.6 to 294 mm, f/4.69 to 6.1

- lens: US10678030B2/example-3
- source: US10678030B2
- example: Example 3, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 68.6 to 294
- f_number: 4.69 to 6.1
- half_field_deg: 11.87 to 2.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 15 elements with spherical surfaces only. The
focal length is 68.6 to 294 mm at f/4.69 to 6.1, with a half field of 11.87 to 2.73 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 68.6 | 4.69 | 11.87 | 4.964 | 29.909 | 3.666 | 20.866 | 38.513228 |
| 2 | 100 | 4.72 | 8.02 | 31.058 | 24.05 | 4.368 | 20.163 | 38.726259 |
| 3 | 294 | 6.1 | 2.73 | 63.669 | 2 | 2.697 | 21.834 | 64.722668 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.012 | 5.59 | 1.5168 / 63.88 | element 1 |
| 2 | -356.7115 | 0.2 | air |  |
| 3 | 87.0822 | 1.5 | 1.62004 / 36.4 | element 2 |
| 4 | 36.8924 | 7.184 | 1.5168 / 63.88 | element 3 |
| 5 | 131.1594 | d5 | air |  |
| 6 | -122.1413 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 20.491 | 3.496 | 1.80518 / 25.45 | element 5 |
| 8 | 49.8357 | 2.47 | air |  |
| 9 | -48.8699 | 1 | 1.7725 / 49.62 | element 6 |
| 10 | 8360.2394 | d10 | air |  |
| 11 | 56.6713 | 3.785 | 1.58913 / 61.22 | element 7 |
| 12 | -64.2309 | 0.2 | air |  |
| 13 | 35.4309 | 4.669 | 1.48749 / 70.31 | element 8 |
| 14 | -48.4394 | 1 | 1.801 / 34.92 | element 9 |
| 15 | 159.7328 | 1.86 | air |  |
| 16 | infinity | 16.684 | air | stop |
| 17 | 57.8297 | 1 | 1.801 / 34.92 | element 10 |
| 18 | 19.6163 | 4.946 | 1.48749 / 70.31 | element 11 |
| 19 | -96.4204 | 0.2 | air |  |
| 20 | 27.1066 | 2.717 | 1.62004 / 36.4 | element 12 |
| 21 | 65.2029 | d21 | air |  |
| 22 | -157.1131 | 3.395 | 1.64769 / 33.73 | element 13 |
| 23 | -22.3553 | 1 | 1.56883 / 56 | element 14 |
| 24 | 25.0407 | d24 | air |  |
| 25 | 46.5745 | 2.5 | 1.62004 / 36.4 | element 15 |
| 26 | 60 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68.6 | mm | 0.274 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.52 | mm | 0.154 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.87 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.73 | mm | 0.155 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.02 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.73 | mm | 0.259 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.73 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
