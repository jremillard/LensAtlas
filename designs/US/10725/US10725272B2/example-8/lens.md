# Zoom lens, 14 elements, 72.1 to 292 mm, f/4.71 to 6.49

- lens: US10725272B2/example-8
- source: US10725272B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.71 to 6.49
- half_field_deg: 11.29 to 2.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, imaging apparatus and method for manufacturing variable magnification optical system". It
has 14 elements with spherical surfaces only. The focal length is 72.1 to 292 mm at f/4.71 to 6.49,
with a half field of 11.29 to 2.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.71 | 11.29 | 2.5 | 32.517 | 10.875 | 6.586 | 43.072114 |
| 2 | 100 | 4.69 | 8.03 | 24.944 | 27.845 | 12.288 | 6.43 | 42.886943 |
| 3 | 292 | 6.49 | 2.75 | 52.518 | 2.15 | 16.347 | 6.515 | 70.022531 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94 | 5.6 | 1.5168 / 63.88 | element 1 |
| 2 | -475.1178 | 0.2 | air |  |
| 3 | 128 | 1.7 | 1.62004 / 36.4 | element 2 |
| 4 | 39.6 | 8 | 1.5168 / 63.88 | element 3 |
| 5 | 485.7465 | d5 | air |  |
| 6 | -132.521 | 1.3 | 1.6968 / 55.52 | element 4 |
| 7 | 20.5172 | 4 | 1.84666 / 23.8 | element 5 |
| 8 | 68.1 | 2.042 | air |  |
| 9 | -63.5 | 1.2 | 1.85026 / 32.35 | element 6 |
| 10 | 115.6235 | d10 | air |  |
| 11 | 101.8918 | 3.4 | 1.58913 / 61.22 | element 7 |
| 12 | -69.9544 | d12 | air |  |
| 13 | 39.2 | 5.5 | 1.497 / 81.73 | element 8 |
| 14 | -39.2 | 1.3 | 1.85026 / 32.35 | element 9 |
| 15 | 212.6596 | 0.2 | air |  |
| 16 | 51.4164 | 3.7 | 1.48749 / 70.31 | element 10 |
| 17 | -99.0728 | 1.373 | air |  |
| 18 | infinity | 23.152 | air | stop |
| 19 | -80 | 3.3 | 1.801 / 34.92 | element 11 |
| 20 | -17.8244 | 1 | 1.7 / 48.11 | element 12 |
| 21 | 29.4302 | 2 | air |  |
| 22 | 34.1234 | 3.8 | 1.60342 / 38.03 | element 13 |
| 23 | -54.6969 | d23 | air |  |
| 24 | -20.3466 | 1 | 1.7725 / 49.62 | element 14 |
| 25 | -34.1069 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.07 | mm | 0.172 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.29 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.89 | mm | 0.172 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.03 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.02 | mm | 0.28 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.75 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
