# Zoom lens, 14 elements, 72.1 to 292 mm, f/4.69 to 6.54

- lens: US10725272B2/example-6
- source: US10725272B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.69 to 6.54
- half_field_deg: 11.28 to 2.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, imaging apparatus and method for manufacturing variable magnification optical system". It
has 14 elements with spherical surfaces only. The focal length is 72.1 to 292 mm at f/4.69 to 6.54,
with a half field of 11.28 to 2.75 degrees. The table gives 3 positions.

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
| 1 | 72.1 | 4.69 | 11.28 | 2.5 | 33.481 | 11.047 | 38.935813 |
| 2 | 100 | 4.66 | 8.02 | 25.118 | 28.557 | 13.692 | 38.520685 |
| 3 | 292 | 6.54 | 2.75 | 52.806 | 2.155 | 17.068 | 65.933844 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94 | 5.6 | 1.5168 / 63.88 | element 1 |
| 2 | -475.5757 | 0.2 | air |  |
| 3 | 128 | 1.7 | 1.62004 / 36.4 | element 2 |
| 4 | 39.6 | 8 | 1.5168 / 63.88 | element 3 |
| 5 | 425.5305 | d5 | air |  |
| 6 | -190 | 1.3 | 1.6968 / 55.52 | element 4 |
| 7 | 20.4656 | 4.3 | 1.84666 / 23.8 | element 5 |
| 8 | 66.5049 | 2.063 | air |  |
| 9 | -61.8359 | 1.2 | 1.85026 / 32.35 | element 6 |
| 10 | 109.1965 | d10 | air |  |
| 11 | 128.7113 | 3.3 | 1.58913 / 61.22 | element 7 |
| 12 | -63.7222 | d12 | air |  |
| 13 | 37 | 5.4 | 1.497 / 81.73 | element 8 |
| 14 | -45.9212 | 1.3 | 1.85026 / 32.35 | element 9 |
| 15 | 148.3744 | 0.2 | air |  |
| 16 | 45.105 | 3.6 | 1.48749 / 70.31 | element 10 |
| 17 | -172.8812 | 4 | air |  |
| 18 | infinity | 26.764 | air | stop |
| 19 | -95.3704 | 3.9 | 1.7495 / 35.25 | element 11 |
| 20 | -14.2257 | 1 | 1.6968 / 55.52 | element 12 |
| 21 | 24.157 | 2.279 | air |  |
| 22 | 26.2427 | 4 | 1.62004 / 36.4 | element 13 |
| 23 | -55 | 2.25 | air |  |
| 24 | -20.2886 | 1 | 1.84666 / 23.8 | element 14 |
| 25 | -34 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.93 | mm | 0.156 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.28 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.52 | mm | 0.154 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.02 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.93 | mm | 0.264 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.75 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
