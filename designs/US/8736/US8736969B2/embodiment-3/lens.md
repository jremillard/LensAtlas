# Zoom lens, 22 elements, 11 to 396 mm, f/2.2 to 3.38

- lens: US8736969B2/embodiment-3
- source: US8736969B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11 to 396
- f_number: 2.2 to 3.38
- half_field_deg: 26.57 to 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 22 elements with spherical surfaces only. The focal length is 11 to 396
mm at f/2.2 to 3.38, with a half field of 26.57 to 0.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d18 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 11 | 2.2 | 26.57 | 0.49 | 168.9 | 16.53 | 2.29 |
| 2 | 396 | 3.38 | 0.8 | 168.59 | 7.41 | 5.24 | 6.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6470.438 | 4.65 | 1.83481 / 42.7 | element 1 |
| 2 | 263.789 | 0.41 | air |  |
| 3 | 257.191 | 21.87 | 1.43387 / 95.1 | element 2 |
| 4 | -302.578 | 19 | air |  |
| 5 | 621.481 | 7.9 | 1.43387 / 95.1 | element 3 |
| 6 | -1303.007 | 0.31 | air |  |
| 7 | 309.039 | 8.29 | 1.43387 / 95.1 | element 4 |
| 8 | 2256.312 | 0.31 | air |  |
| 9 | 123.648 | 12.21 | 1.43387 / 95.1 | element 5 |
| 10 | 354.946 | d10 | air |  |
| 11 | 73.35 | 1.52 | 1.883 / 40.8 | element 6 |
| 12 | 33.14 | 10.5 | air |  |
| 13 | -62.561 | 1.37 | 1.816 / 46.6 | element 7 |
| 14 | 795.04 | 0.12 | air |  |
| 15 | 379.309 | 6.48 | 1.80809 / 22.8 | element 8 |
| 16 | -44.844 | 1.05 | air |  |
| 17 | -42.112 | 1.67 | 1.816 / 46.6 | element 9 |
| 18 | -869.744 | d18 | air |  |
| 19 | -50.6 | 1.3 | 1.717 / 47.9 | element 10 |
| 20 | 52.827 | 4.68 | 1.84649 / 23.9 | element 11 |
| 21 | 257.215 | d21 | air |  |
| 22 | 169.314 | 6.97 | 1.62041 / 60.3 | element 12 |
| 23 | -65.411 | 0.15 | air |  |
| 24 | 165.633 | 6.27 | 1.51633 / 64.1 | element 13 |
| 25 | -81.067 | d25 | air |  |
| 26 | infinity | 3 | air | stop |
| 27 | 35.669 | 4.73 | 1.48749 / 70.2 | element 14 |
| 28 | 173.744 | 1.3 | 1.6398 / 34.5 | element 15 |
| 29 | 71.458 | 2.98 | air |  |
| 30 | 84.57 | 5.43 | 1.48749 / 70.2 | element 16 |
| 31 | -40.308 | 1.5 | 1.883 / 40.8 | element 17 |
| 32 | 53.151 | 48 | air |  |
| 33 | -103.809 | 3.77 | 1.497 / 81.5 | element 18 |
| 34 | -33.997 | 0.47 | air |  |
| 35 | 68.848 | 3.15 | 1.51742 / 52.4 | element 19 |
| 36 | 257.071 | 1.47 | air |  |
| 37 | 23.946 | 6.16 | 1.51742 / 52.4 | element 20 |
| 38 | -119.197 | 1.2 | 1.83481 / 42.7 | element 21 |
| 39 | 25.438 | 2.02 | air |  |
| 40 | 37.34 | 3.52 | 1.48749 / 70.2 | element 22 |
| 41 | 460.304 | 3.8 | air |  |
| 42 | infinity | 33 | 1.60859 / 46.4 |  |
| 43 | infinity | 13.2 | 1.5168 / 64.2 |  |
| 44 | infinity | 7.72 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.72 | mm | 0.0309 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 26.57 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 396 | mm | 1.58 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.72 | mm | 0.198 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 0.8 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 5.34907): the printed height is that without distortion.
