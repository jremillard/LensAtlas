# Zoom lens, 14 elements, 72.1 to 292 mm, f/4.7 to 6.53

- lens: US10725272B2/example-5
- source: US10725272B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.7 to 6.53
- half_field_deg: 11.31 to 2.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, imaging apparatus and method for manufacturing variable magnification optical system". It
has 14 elements with spherical surfaces only. The focal length is 72.1 to 292 mm at f/4.7 to 6.53,
with a half field of 11.31 to 2.75 degrees. The table gives 3 positions.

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
| 1 | 72.1 | 4.7 | 11.31 | 3.001 | 33.373 | 11.187 | 39.608857 |
| 2 | 100 | 4.63 | 8.04 | 26.619 | 28.524 | 12.162 | 38.519166 |
| 3 | 292 | 6.53 | 2.75 | 53.461 | 2 | 17.1 | 66.606601 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90 | 5.6 | 1.5168 / 63.88 | element 1 |
| 2 | -517.385 | 0.2 | air |  |
| 3 | 123.0815 | 1.7 | 1.62004 / 36.4 | element 2 |
| 4 | 39 | 7.8 | 1.5168 / 63.88 | element 3 |
| 5 | 324.1762 | d5 | air |  |
| 6 | -110 | 1.3 | 1.6968 / 55.52 | element 4 |
| 7 | 21.2201 | 3.957 | 1.84666 / 23.8 | element 5 |
| 8 | 73.0429 | 1.848 | air |  |
| 9 | -75.3714 | 1.2 | 1.85026 / 32.35 | element 6 |
| 10 | 106.1768 | d10 | air |  |
| 11 | 148.9696 | 3.374 | 1.58913 / 61.22 | element 7 |
| 12 | -56.4978 | d12 | air |  |
| 13 | 28.2564 | 5.746 | 1.497 / 81.73 | element 8 |
| 14 | -48.4258 | 1.2 | 1.84666 / 23.8 | element 9 |
| 15 | -580.3411 | 2.897 | air |  |
| 16 | infinity | 23.051 | air | stop |
| 17 | -77 | 3.951 | 1.72825 / 28.38 | element 10 |
| 18 | -14.4874 | 1 | 1.67003 / 47.14 | element 11 |
| 19 | 29.3362 | 2.5 | air |  |
| 20 | 29.8903 | 5.51 | 1.62004 / 36.4 | element 12 |
| 21 | -17.4201 | 1 | 1.84666 / 23.8 | element 13 |
| 22 | -35.2773 | 7.314 | air |  |
| 23 | -22.7541 | 1 | 1.7725 / 49.62 | element 14 |
| 24 | -46.273 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.61 | mm | 0.158 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.31 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.52 | mm | 0.154 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.04 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.61 | mm | 0.266 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.75 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
