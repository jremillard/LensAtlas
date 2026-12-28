# Zoom lens, 17 elements, 72.1 to 292 mm, f/4.61 to 5.87

- lens: US11175485B2/example-7
- source: US11175485B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.61 to 5.87
- half_field_deg: 16.76 to 4.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus, imaging
apparatus and method for manufacturing the zoom optical system". It has 17 elements with spherical
surfaces only. The focal length is 72.1 to 292 mm at f/4.61 to 5.87, with a half field of 16.76 to
4.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.61 | 16.76 | 2 | 43.342 | 2 | 19.235 | 38.522777 |
| 2 | 99.9 | 4.79 | 11.95 | 25.429 | 33.718 | 3.21 | 18.025 | 41.373574 |
| 3 | 292 | 5.87 | 4.14 | 72.273 | 2 | 3.71 | 17.525 | 61.524976 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 268.8673 | 3.827 | 1.48749 / 70.31 | element 1 |
| 2 | -1922.6559 | 0.2 | air |  |
| 3 | 111.586 | 1.7 | 1.62004 / 36.4 | element 2 |
| 4 | 61.6123 | 8.761 | 1.497 / 81.73 | element 3 |
| 5 | -1745.4439 | d5 | air |  |
| 6 | 124.2629 | 1 | 1.7725 / 49.62 | element 4 |
| 7 | 34.3759 | 7.147 | air |  |
| 8 | 35.3149 | 5.189 | 1.60342 / 38.03 | element 5 |
| 9 | -190.5775 | 1 | 1.7725 / 49.62 | element 6 |
| 10 | 75.4448 | 4.904 | air |  |
| 11 | -65.296 | 1 | 1.67003 / 47.14 | element 7 |
| 12 | 37.2634 | 3.301 | 1.80518 / 25.45 | element 8 |
| 13 | 119.9726 | d13 | air |  |
| 14 | 80.9765 | 3.968 | 1.7725 / 49.62 | element 9 |
| 15 | -78.4621 | 0.2 | air |  |
| 16 | 33.212 | 5.701 | 1.497 / 81.73 | element 10 |
| 17 | -56.7466 | 1.2 | 1.85026 / 32.35 | element 11 |
| 18 | 108.8392 | 1.685 | air |  |
| 19 | infinity | 18.569 | air | stop |
| 20 | 40.1917 | 1.2 | 1.85026 / 32.35 | element 12 |
| 21 | 18.3878 | 4.752 | 1.54814 / 45.79 | element 13 |
| 22 | -98.0255 | d22 | air |  |
| 23 | -121.4042 | 2.367 | 1.7552 / 27.57 | element 14 |
| 24 | -36.6433 | 2.111 | air |  |
| 25 | -37.5895 | 1 | 1.7725 / 49.62 | element 15 |
| 26 | 35.8631 | d26 | air |  |
| 27 | -21 | 1.3 | 1.60311 / 60.69 | element 16 |
| 28 | -30.2149 | 0.2 | air |  |
| 29 | 95.7916 | 3.938 | 1.67003 / 47.14 | element 17 |
| 30 | -115.9256 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.52 | mm | 0.154 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.76 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 99.9 | mm | 0.4 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.37 | mm | 0.165 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.95 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.52 | mm | 0.246 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.14 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
