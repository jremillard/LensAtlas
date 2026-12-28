# Telephoto lens, 15 elements, 584.98 mm, f/4.12

- lens: US10228534B2/example-3
- source: US10228534B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 584.98
- f_number: 4.12
- half_field_deg: 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 15 elements with spherical surfaces only. The focal length is
584.98 mm at f/4.12, with a half field of 2.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 302.631 | 13.68 | 1.53172 / 48.8 | element 1 |
| 2 | -1528.554 | 150 | air |  |
| 3 | 111.159 | 17.83 | 1.43387 / 95.1 | element 2 |
| 4 | -262.152 | 0.3 | air |  |
| 5 | -272.66 | 3.8 | 1.738 / 32.3 | element 3 |
| 6 | 128.018 | 0.5 | air |  |
| 7 | 82.578 | 13.73 | 1.43387 / 95.1 | element 4 |
| 8 | 648.537 | 62.47 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 74.152 | 9.64 | 1.80809 / 22.8 | element 5 |
| 11 | -92.697 | 1.5 | 1.90315 / 29.8 | element 6 |
| 12 | 56.781 | 48.06 | air |  |
| 13 | 100.319 | 1.8 | 1.80809 / 22.8 | element 7 |
| 14 | 56.27 | 4.4 | 1.90366 / 31.3 | element 8 |
| 15 | 157.977 | 5.05 | air |  |
| 16 | 69.858 | 4.69 | 1.85478 / 24.8 | element 9 |
| 17 | -79.548 | 1.62 | 1.76385 / 48.5 | element 10 |
| 18 | 39.816 | 2.99 | air |  |
| 19 | -78.851 | 1.57 | 1.91082 / 35.3 | element 11 |
| 20 | 119.107 | 3.02 | air |  |
| 21 | 122.941 | 4.72 | 1.51633 / 64.1 | element 12 |
| 22 | -49.179 | 2.56 | air |  |
| 23 | -43.755 | 1.7 | 1.76385 / 48.5 | element 13 |
| 24 | -95.999 | 22.67 | air |  |
| 25 | 218.669 | 8.46 | 1.738 / 32.3 | element 14 |
| 26 | -43.667 | 1.9 | 1.92286 / 18.9 | element 15 |
| 27 | -79.787 | 85.94 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 584.98 | mm | 2.34 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 85.94 | mm | 0.344 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.12 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
