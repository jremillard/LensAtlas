# Zoom lens, 10 elements, 18.5 to 50 mm, f/3.6 to 5.8

- lens: US8958007B2/example-5
- source: US8958007B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 50
- f_number: 3.6 to 5.8
- half_field_deg: 36.44 to 15.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements with spherical surfaces only. The focal length is 18.5 to 50 mm at
f/3.6 to 5.8, with a half field of 36.44 to 15.28 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 36.44 | 36.33 | 4.68 | 2.57 | 35.58 |
| 2 | 31.11 | 4.47 | 23.7 | 13.42 | 4.76 | 2.5 | 48.35 |
| 3 | 50 | 5.8 | 15.28 | 0.78 | 4.87 | 2.38 | 67.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 310.436 | 3.3 | 1.48749 / 70.2 | element 1 |
| 2 | -230.483 | 0.5 | air |  |
| 3 | 45.088 | 1.5 | 1.713 / 53.9 | element 2 |
| 4 | 20.159 | 6.05 | air |  |
| 5 | 97.112 | 1.2 | 1.804 / 46.6 | element 3 |
| 6 | 18.611 | 5.05 | air |  |
| 7 | 22.392 | 3.2 | 1.78472 / 25.7 | element 4 |
| 8 | 41.867 | d8 | air |  |
| 9 | 43.537 | 2 | 1.51633 / 64.1 | element 5 |
| 10 | -142.905 | d10 | air |  |
| 11 | -33.034 | 0.9 | 1.7725 / 49.6 | element 6 |
| 12 | -107.007 | d12 | air |  |
| 13 | 30.085 | 3 | 1.6779 / 55.3 | element 7 |
| 14 | -48.521 | 1.04 | air |  |
| 15 | infinity | 0.96 | air | stop |
| 16 | 20.035 | 2.5 | 1.60311 / 60.6 | element 8 |
| 17 | 125.173 | 0.96 | air |  |
| 18 | -44.652 | 2.27 | 1.738 / 32.3 | element 9 |
| 19 | 16.582 | 3.66 | air |  |
| 20 | 79.003 | 2.5 | 1.51742 / 52.4 | element 10 |
| 21 | -24.691 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.58 | mm | 0.142 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.44 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 31.11 | mm | 0.124 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.35 | mm | 0.193 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.7 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.51 | mm | 0.27 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.28 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 12.8816), `ih_2` (calculated 13.3841): the printed height
  is that without distortion.
