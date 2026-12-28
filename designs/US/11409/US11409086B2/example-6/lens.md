# Zoom lens, 17 elements, 51.27 to 244.63 mm, f/4.64 to 6.43

- lens: US11409086B2/example-6
- source: US11409086B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.27 to 244.63
- f_number: 4.64 to 6.43
- half_field_deg: 16.2 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 17 elements with
spherical surfaces only. The focal length is 51.27 to 244.63 mm at f/4.64 to 6.43, with a half field
of 16.2 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d24 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.27 | 4.64 | 16.2 | 11.4 | 36.081 | 4.763 | 28.854 | 17.347 |
| 2 | 86.15 | 5.28 | 9.4 | 34.72 | 22.431 | 7.799 | 24.848 | 23.137 |
| 3 | 244.63 | 6.43 | 3.3 | 70.201 | 3 | 3 | 26.29 | 40.477 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.47132 | 4.09 | 1.5168 / 64.1 | element 1 |
| 2 | -1133.5775 | 0.1 | air |  |
| 3 | 117.3809 | 2.3 | 1.60342 / 38 | element 2 |
| 4 | 41.0576 | 6.3 | 1.48749 / 70.3 | element 3 |
| 5 | 450 | d5 | air |  |
| 6 | 268.8 | 1.2 | 1.79952 / 42.1 | element 4 |
| 7 | 48.94615 | 2.3 | air |  |
| 8 | -47.17533 | 1.2 | 1.795 / 45.3 | element 5 |
| 9 | 47.57821 | 2.22 | 1.94595 / 18 | element 6 |
| 10 | -261.40114 | 0.65 | air |  |
| 11 | -88.50282 | 1 | 1.95375 / 32.3 | element 7 |
| 12 | -457.30902 | d12 | air |  |
| 13 | 74.4532 | 4.69 | 1.497 / 81.6 | element 8 |
| 14 | -26.85628 | 1.25 | 1.90366 / 31.3 | element 9 |
| 15 | -70.82707 | 0.1 | air |  |
| 16 | 34.87737 | 2.53 | 1.56883 / 56 | element 10 |
| 17 | 753.45804 | 2 | air |  |
| 18 | infinity | 14.926 | air | stop |
| 19 | 63.90081 | 1.65 | 1.902 / 25.3 | element 11 |
| 20 | 26.1526 | 0.955 | air |  |
| 21 | 85 | 2.21 | 1.744 / 44.8 | element 12 |
| 22 | -85.0001 | 0.1 | air |  |
| 23 | 24.32112 | 2.36 | 1.744 / 44.8 | element 13 |
| 24 | 64.74483 | d24 | air |  |
| 25 | 40.01001 | 2.49 | 1.80518 / 25.4 | element 14 |
| 26 | -52.73825 | 1.25 | 1.8044 / 39.6 | element 15 |
| 27 | 21.52211 | d27 | air |  |
| 28 | -39.08091 | 3.32 | 1.56384 / 60.7 | element 16 |
| 29 | -20.68916 | 0.32 | air |  |
| 30 | -24.78916 | 1.25 | 1.91082 / 35.2 | element 17 |
| 31 | -53.86318 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.27 | mm | 0.205 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.347 | mm | 0.0694 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.2 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 86.15 | mm | 0.345 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.137 | mm | 0.0925 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.4 deg, position 2 | 14.5 | mm | 0.29 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 244.63 | mm | 0.979 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.477 | mm | 0.162 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.3 deg, position 3 | 14.5 | mm | 0.29 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
