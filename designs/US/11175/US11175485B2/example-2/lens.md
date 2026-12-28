# Zoom lens, 18 elements, 72.1 to 292 mm, f/4.53 to 5.88

- lens: US11175485B2/example-2
- source: US11175485B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.53 to 5.88
- half_field_deg: 16.99 to 4.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus, imaging
apparatus and method for manufacturing the zoom optical system". It has 18 elements with spherical
surfaces only. The focal length is 72.1 to 292 mm at f/4.53 to 5.88, with a half field of 16.99 to
4.22 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d25 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.53 | 16.99 | 2.861 | 5.727 | 30.5 | 2.246 | 22.411 | 39.118806 |
| 2 | 100 | 4.89 | 12.24 | 18.057 | 5.812 | 23.259 | 3.634 | 21.023 | 46.275056 |
| 3 | 292 | 5.88 | 4.22 | 57.861 | 6.883 | 2 | 3.634 | 21.023 | 66.455819 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.5723 | 4.6 | 1.48749 / 70.32 | element 1 |
| 2 | infinity | 0.2 | air |  |
| 3 | 96.9007 | 1.8 | 1.62004 / 36.4 | element 2 |
| 4 | 47.8324 | 7.2 | 1.497 / 81.61 | element 3 |
| 5 | 361.3792 | d5 | air |  |
| 6 | 139.8663 | 1.7 | 1.6968 / 55.52 | element 4 |
| 7 | 33.7621 | 6.806 | air |  |
| 8 | 33.5312 | 5.5 | 1.78472 / 25.64 | element 5 |
| 9 | -139.8348 | 0.637 | air |  |
| 10 | -492.062 | 1.3 | 1.804 / 46.6 | element 6 |
| 11 | 35.1115 | d11 | air |  |
| 12 | -34.6163 | 1.2 | 1.834 / 37.18 | element 7 |
| 13 | -377.1306 | d13 | air |  |
| 14 | 74.8969 | 1.2 | 1.801 / 34.92 | element 8 |
| 15 | 31.6202 | 5.9 | 1.64 / 60.19 | element 9 |
| 16 | -69.0444 | 1.5 | air |  |
| 17 | 34.2668 | 6 | 1.48749 / 70.32 | element 10 |
| 18 | -42.8334 | 1.3 | 1.8061 / 40.97 | element 11 |
| 19 | 434.9585 | 2.7 | air |  |
| 20 | infinity | 14.312 | air | stop |
| 21 | 350 | 1.2 | 1.834 / 37.18 | element 12 |
| 22 | 30.4007 | 4.8 | 1.5168 / 63.88 | element 13 |
| 23 | -98.0361 | 0.2 | air |  |
| 24 | 68.9306 | 2.8 | 1.801 / 34.92 | element 14 |
| 25 | -129.3404 | d25 | air |  |
| 26 | -90.5065 | 2.2 | 1.80518 / 25.45 | element 15 |
| 27 | -44.1796 | 6.5 | air |  |
| 28 | -37.6907 | 1 | 1.7725 / 49.62 | element 16 |
| 29 | 68.3 | d29 | air |  |
| 30 | -24.5545 | 1.4 | 1.62004 / 36.4 | element 17 |
| 31 | -41.707 | 0.2 | air |  |
| 32 | 106 | 3.8 | 1.67003 / 47.14 | element 18 |
| 33 | -106 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.12 | mm | 0.156 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.99 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.27 | mm | 0.185 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.46 | mm | 0.266 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
