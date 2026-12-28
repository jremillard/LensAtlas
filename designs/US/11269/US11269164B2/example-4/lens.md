# Zoom lens, 16 elements, 72.1 to 292 mm, f/4.68 to 6.19

- lens: US11269164B2/example-4
- source: US11269164B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.68 to 6.19
- half_field_deg: 16.89 to 4.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus, imaging
apparatus and method for manufacturing the zoom optical system". It has 16 elements with spherical
surfaces only. The focal length is 72.1 to 292 mm at f/4.68 to 6.19, with a half field of 16.89 to
4.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d25 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.68 | 16.89 | 2 | 30 | 2.777 | 64.995466 |
| 2 | 100 | 4.9 | 11.96 | 22.956 | 25.721 | 2.495 | 69.555123 |
| 3 | 292 | 6.19 | 4.11 | 58 | 2 | 5.785 | 89.980011 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.8083 | 4.6 | 1.48749 / 70.32 | element 1 |
| 2 | infinity | 0.2 | air |  |
| 3 | 111.5077 | 1.8 | 1.62004 / 36.4 | element 2 |
| 4 | 51.2894 | 7.2 | 1.497 / 81.61 | element 3 |
| 5 | -4057.4569 | d5 | air |  |
| 6 | 1232.8716 | 1.7 | 1.6968 / 55.52 | element 4 |
| 7 | 32.6209 | 3.624 | air |  |
| 8 | 33.118 | 5.224 | 1.78472 / 25.64 | element 5 |
| 9 | -126.9611 | 1.768 | air |  |
| 10 | -243.64 | 1.3 | 1.7725 / 49.62 | element 6 |
| 11 | 37.7537 | 4.3 | air |  |
| 12 | -33.1285 | 1.2 | 1.85026 / 32.35 | element 7 |
| 13 | -124.4232 | d13 | air |  |
| 14 | 80.2408 | 1.2 | 1.801 / 34.92 | element 8 |
| 15 | 32.8582 | 5.862 | 1.64 / 60.19 | element 9 |
| 16 | -70.914 | 1.5 | air |  |
| 17 | 40.5722 | 6 | 1.48749 / 70.32 | element 10 |
| 18 | -43.0594 | 1.3 | 1.8061 / 40.97 | element 11 |
| 19 | -2388.6437 | 2.7 | air |  |
| 20 | infinity | 18.922 | air | stop |
| 21 | 812.4602 | 1.2 | 1.834 / 37.18 | element 12 |
| 22 | 34.5376 | 5.275 | 1.5168 / 63.88 | element 13 |
| 23 | -59.1982 | 0.2 | air |  |
| 24 | 75.5608 | 3.209 | 1.801 / 34.92 | element 14 |
| 25 | -197.1038 | d25 | air |  |
| 26 | -76.9453 | 2.263 | 1.80518 / 25.45 | element 15 |
| 27 | -41.7537 | 6.5 | air |  |
| 28 | -33.9973 | 1 | 1.7725 / 49.62 | element 16 |
| 29 | 132.3165 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 64.99 | mm | 0.26 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.89 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.56 | mm | 0.278 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.96 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 89.99 | mm | 0.36 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.11 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
