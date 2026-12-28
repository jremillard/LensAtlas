# Zoom lens, 17 elements, 123.22 to 185.31 mm, f/3.88 to 5.84

- lens: US10254519B2/example-2
- source: US10254519B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 123.22 to 185.31
- f_number: 3.88 to 5.84
- half_field_deg: 10.1 to 6.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable-power optical system, optical device, and
method for manufacturing variable-power optical system". It has 17 elements with spherical surfaces
only. The focal length is 123.22 to 185.31 mm at f/3.88 to 5.84, with a half field of 10.1 to 6.55
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d23 | d28 | d32 |
|---|---|---|---|---|---|---|
| 1 | 123.22 | 3.88 | 10.1 | 31.434 | 18.957 | 38.727239 |
| 2 | 185.31 | 5.84 | 6.55 | 2.924 | 2.461 | 83.73101 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.255 | 1.7725 / 49.62 | element 1 |
| 2 | -149.7393 | 0.2 | air |  |
| 3 | 115.796 | 10.155 | 1.603 / 65.44 | element 2 |
| 4 | -58.7006 | 1 | 1.84666 / 23.78 | element 3 |
| 5 | 433.9357 | 0.2 | air |  |
| 6 | 62.0332 | 6.238 | 1.7725 / 49.62 | element 4 |
| 7 | 738.5282 | 3.807 | air |  |
| 8 | -100.5363 | 1 | 1.603 / 65.44 | element 5 |
| 9 | 52.2943 | 2.602 | air |  |
| 10 | 551.0548 | 4.504 | 1.84666 / 23.78 | element 6 |
| 11 | -58.858 | 0.2 | air |  |
| 12 | -82.6298 | 1 | 1.71999 / 50.27 | element 7 |
| 13 | 72.9681 | 24.576 | air |  |
| 14 | 95.9148 | 4.281 | 1.58913 / 61.22 | element 8 |
| 15 | -102.6625 | 0.2 | air |  |
| 16 | 75.7503 | 4.344 | 1.60311 / 60.69 | element 9 |
| 17 | -114.4692 | 2 | air |  |
| 18 | -672.3722 | 1 | 1.804 / 46.6 | element 10 |
| 19 | 24.7527 | 3.928 | 1.7552 / 27.57 | element 11 |
| 20 | 66.7085 | 2.861 | air |  |
| 21 | infinity | 2 | air | stop |
| 22 | -85.9304 | 1 | 1.8061 / 40.97 | element 12 |
| 23 | 95.3522 | d23 | air |  |
| 24 | 95.3673 | 5.651 | 1.6968 / 55.52 | element 13 |
| 25 | -118.9467 | 0.2 | air |  |
| 26 | 66.6897 | 8.716 | 1.603 / 65.44 | element 14 |
| 27 | -54.4336 | 1 | 1.84666 / 23.78 | element 15 |
| 28 | -696.6117 | d28 | air |  |
| 29 | 120.5984 | 4.728 | 1.84666 / 23.78 | element 16 |
| 30 | -117.3765 | 1.901 | air |  |
| 31 | -101.1736 | 1 | 1.801 / 34.92 | element 17 |
| 32 | 43.5585 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 123.22 | mm | 0.493 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.73 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 10.1 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 185.31 | mm | 0.741 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 83.74 | mm | 0.335 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
