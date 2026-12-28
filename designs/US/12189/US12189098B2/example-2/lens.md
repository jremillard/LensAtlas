# Zoom lens, 10 elements, 66 to 173 mm, f/4.12 to 4.84

- lens: US12189098B2/example-2
- source: US12189098B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 66 to 173
- f_number: 4.12 to 4.84
- half_field_deg: 9.13 to 3.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
10 elements with spherical surfaces only. The focal length is 66 to 173 mm at f/4.12 to 4.84, with a
half field of 9.13 to 3.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 66 | 4.12 | 9.13 | 1.66 | 34.58 | 19.12 | 12.57 | 19.19 |
| 2 | 109.71 | 4.84 | 5.46 | 19.08 | 17.16 | 21.46 | 16.3 | 13.12 |
| 3 | 173 | 4.84 | 3.44 | 33.33 | 2.91 | 19.82 | 22.9 | 8.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.144 | 3.1 | 1.497 / 81.6 | element 1 |
| 2 | -187.144 | 0.2 | air |  |
| 3 | 37.843 | 5.37 | 1.59522 / 67.7 | element 2 |
| 4 | 224.478 | 12.32 | air |  |
| 5 | -5366.802 | 1.2 | 2.001 / 29.1 | element 3 |
| 6 | 61.733 | d6 | air |  |
| 7 | -182.674 | 0.7 | 1.883 / 40.8 | element 4 |
| 8 | 19.525 | 1.77 | 1.94594 / 18 | element 5 |
| 9 | 40.864 | d9 | air |  |
| 10 | 33.896 | 3.93 | 1.62299 / 58.2 | element 6 |
| 11 | -50.266 | 0.2 | air |  |
| 12 | 38.215 | 3.9 | 1.59522 / 67.7 | element 7 |
| 13 | -33.355 | 0.8 | 2.00069 / 25.5 | element 8 |
| 14 | 520.525 | 0.71 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | -33.703 | 0.7 | 1.59282 / 68.6 | element 9 |
| 17 | 18.434 | d17 | air |  |
| 18 | 56.45 | 4.14 | 1.95375 / 32.3 | element 10 |
| 19 | -55.914 | d19 | air |  |
| 20 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 66 | mm | 0.264 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 20.98 | mm | 0.0839 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 9.13 deg, position 1 | 10.72 | mm | 0.214 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 109.71 | mm | 0.439 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.91 | mm | 0.0596 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.46 deg, position 2 | 10.72 | mm | 0.214 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 173 | mm | 0.692 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.94 | mm | 0.0865 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.44 deg, position 3 | 10.72 | mm | 0.214 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
