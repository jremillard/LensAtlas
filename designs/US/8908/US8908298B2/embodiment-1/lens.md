# Zoom lens, 14 elements, 15.3 to 44.1 mm, f/2.8 to 3.6

- lens: US8908298B2/embodiment-1
- source: US8908298B2
- example: Numerical Embodiment 1, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.3 to 44.1
- f_number: 2.8 to 3.6
- half_field_deg: 17.3 to 5.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and electronic
imaging apparatus using the same". It has 14 elements with spherical surfaces only. The focal length
is 15.3 to 44.1 mm at f/2.8 to 3.6, with a half field of 17.3 to 5.9 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d16 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.3 | 2.8 | 17.3 | 9.94 | 5.53 | 4.656 | 12.279 | 0.526116 |
| 2 | 26 | 3.3 | 10.1 | 20.139 | 2.925 | 2.016 | 16.113 | 0.523793 |
| 3 | 44.1 | 3.6 | 5.9 | 31.784 | 1.25 | 0.6 | 17.53 | 0.523741 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.433 | 1 | 1.834 / 37.3 | element 1 |
| 2 | 45.146 | 4.465 | 1.497 / 81.6 | element 2 |
| 3 | -80.907 | 1.565 | air |  |
| 4 | 31.901 | 3.48 | 1.497 / 81.6 | element 3 |
| 5 | 100.848 | d5 | air |  |
| 6 | -103.008 | 0.9 | 1.72916 / 54.7 | element 4 |
| 7 | 15.933 | 0.943 | air |  |
| 8 | 254.817 | 1 | 1.64853 / 57.9 | element 5 |
| 9 | 9.661 | 2.282 | 1.847 / 23.8 | element 6 |
| 10 | 55.564 | 3.346 | air |  |
| 11 | -15.536 | 0.9 | 1.7 / 55.7 | element 7 |
| 12 | 106.94 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 29.456 | 2.457 | 1.48749 / 70.3 | element 8 |
| 15 | -8.401 | 0.9 | 1.805 / 36.7 | element 9 |
| 16 | -17.296 | d16 | air |  |
| 17 | 13.62 | 2.714 | 1.7674 / 50.1 | element 10 |
| 18 | -144.276 | 0.1 | air |  |
| 19 | 12.585 | 2.436 | 1.497 / 81.6 | element 11 |
| 20 | -40.079 | 1.4 | 1.77543 / 37 | element 12 |
| 21 | 8.987 | 1.286 | air |  |
| 22 | 31.383 | 3.58 | 1.83251 / 42.7 | element 13 |
| 23 | -20.595 | 1.455 | air |  |
| 24 | -8.341 | 3.029 | 1.847 / 23.8 | element 14 |
| 25 | -12.048 | d25 | air |  |
| 26 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 27 | infinity | 2.02 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.0612 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.00765 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.3 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.013 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.1 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 44.1 | mm | 0.176 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.0221 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.9 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
