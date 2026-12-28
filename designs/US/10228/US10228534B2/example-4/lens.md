# Telephoto lens, 15 elements, 584.99 mm, f/4.12

- lens: US10228534B2/example-4
- source: US10228534B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 584.99
- f_number: 4.12
- half_field_deg: 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 15 elements with spherical surfaces only. The focal length is
584.99 mm at f/4.12, with a half field of 2.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 303.5 | 14.27 | 1.48749 / 70.2 | element 1 |
| 2 | -1119.197 | 125 | air |  |
| 3 | 133.848 | 18.28 | 1.43387 / 95.1 | element 2 |
| 4 | -278.409 | 1 | air |  |
| 5 | -272.653 | 4.45 | 1.673 / 38.1 | element 3 |
| 6 | 341.744 | 7.63 | air |  |
| 7 | 85.208 | 13.41 | 1.43387 / 95.1 | element 4 |
| 8 | 451.394 | 1 | air |  |
| 9 | 68.525 | 5 | 1.51742 / 52.4 | element 5 |
| 10 | 52.234 | 22.54 | air |  |
| 11 | 477.269 | 7.06 | 1.80809 / 22.8 | element 6 |
| 12 | -180.144 | 2.6 | 1.85025 / 30.1 | element 7 |
| 13 | 158.963 | 51.04 | air |  |
| 14 | infinity | 6.99 | air | stop |
| 15 | 1790.868 | 1.9 | 1.83481 / 42.7 | element 8 |
| 16 | 53.608 | 8.55 | 1.59522 / 67.7 | element 9 |
| 17 | -120.253 | 17.05 | air |  |
| 18 | 99.47 | 4.03 | 1.80518 / 25.4 | element 10 |
| 19 | -110.952 | 1.62 | 1.62299 / 58.2 | element 11 |
| 20 | 41.547 | 4.33 | air |  |
| 21 | -68.903 | 1.57 | 1.7725 / 49.6 | element 12 |
| 22 | 209.179 | 3.12 | air |  |
| 23 | 99.162 | 3.52 | 1.738 / 32.3 | element 13 |
| 24 | -277.851 | 48.07 | air |  |
| 25 | 161.753 | 6.28 | 1.738 / 32.3 | element 14 |
| 26 | -73.339 | 1.9 | 1.92286 / 18.9 | element 15 |
| 27 | -283.372 | 93.89 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 584.99 | mm | 2.34 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 93.89 | mm | 0.376 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.12 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
