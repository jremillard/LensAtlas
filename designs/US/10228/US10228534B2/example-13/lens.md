# Telephoto lens, 17 elements, 488.82 mm, f/4.1

- lens: US10228534B2/example-13
- source: US10228534B2
- example: Numerical Example 13, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 488.82
- f_number: 4.1
- half_field_deg: 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 17 elements with spherical surfaces only. The focal length is
488.82 mm at f/4.1, with a half field of 2.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.339 | 13.35 | 1.5927 / 35.3 | element 1 |
| 2 | 943.811 | 144.8 | air |  |
| 3 | 104.653 | 12 | 1.43387 / 95.1 | element 2 |
| 4 | -116.617 | 0.15 | air |  |
| 5 | -117.086 | 2.3 | 1.85478 / 24.8 | element 3 |
| 6 | 80.844 | 0.15 | air |  |
| 7 | 77.117 | 12.13 | 1.43387 / 95.1 | element 4 |
| 8 | -114.243 | 0.15 | air |  |
| 9 | 95.689 | 3.57 | 1.89286 / 20.4 | element 5 |
| 10 | 129.498 | 4.81 | air |  |
| 11 | -174.822 | 2 | 1.48749 / 70.2 | element 6 |
| 12 | 146.631 | 43.95 | air |  |
| 13 | 107.088 | 10.02 | 1.64769 / 33.8 | element 7 |
| 14 | -72.534 | 2.2 | 1.58913 / 61.1 | element 8 |
| 15 | -4440.551 | 2.95 | air |  |
| 16 | infinity | 8.01 | air | stop |
| 17 | 702.56 | 1.9 | 1.84666 / 23.8 | element 9 |
| 18 | 47.597 | 7.46 | 1.6134 / 44.3 | element 10 |
| 19 | -126.474 | 19.15 | air |  |
| 20 | 122.013 | 3.76 | 1.84666 / 23.8 | element 11 |
| 21 | -71.635 | 1.4 | 1.76385 / 48.5 | element 12 |
| 22 | 34.538 | 6.95 | air |  |
| 23 | -64.82 | 1.4 | 1.76385 / 48.5 | element 13 |
| 24 | 90.115 | 2.28 | air |  |
| 25 | 139.671 | 9.08 | 1.738 / 32.3 | element 14 |
| 26 | -21.978 | 1.7 | 1.76385 / 48.5 | element 15 |
| 27 | -232.122 | 0.96 | air |  |
| 28 | 78.499 | 8.15 | 1.738 / 32.3 | element 16 |
| 29 | -47.55 | 1.9 | 1.89286 / 20.4 | element 17 |
| 30 | -127.714 | 82.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 488.82 | mm | 1.96 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 82.5 | mm | 0.33 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.53 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
