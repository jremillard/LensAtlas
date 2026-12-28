# Zoom lens, 19 elements, 8.5 to 144.5 mm, f/2 to 2.43

- lens: US8456746B2/example-1
- source: US8456746B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.5 to 144.5
- f_number: 2 to 2.43
- half_field_deg: 32.91 to 2.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 19 elements with spherical surfaces only. The focal length is 8.5 to
144.5 mm at f/2 to 2.43, with a half field of 32.91 to 2.18 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 |
|---|---|---|---|---|---|---|
| 1 | 8.5 | 2 | 32.91 | 0.75 | 57.4 | 5.35 |
| 2 | 144.5 | 2.43 | 2.18 | 55.12 | 5.68 | 2.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1215.866 | 2.2 | 1.84666 / 23.8 | element 1 |
| 2 | 108.711 | 6 | air |  |
| 3 | 142.326 | 11.66 | 1.48749 / 70.2 | element 2 |
| 4 | -195.338 | 7.29 | air |  |
| 5 | 120.29 | 9.64 | 1.58913 / 61.1 | element 3 |
| 6 | -239.49 | 0.15 | air |  |
| 7 | 59.619 | 6.41 | 1.72916 / 54.7 | element 4 |
| 8 | 131.851 | d8 | air |  |
| 9 | 181.14 | 0.75 | 1.883 / 40.8 | element 5 |
| 10 | 15.297 | 4.97 | air |  |
| 11 | -126.442 | 5.34 | 1.80809 / 22.8 | element 6 |
| 12 | -15.029 | 0.7 | 1.883 / 40.8 | element 7 |
| 13 | 71.177 | 0.14 | air |  |
| 14 | 25.438 | 3.12 | 1.69895 / 30.1 | element 8 |
| 15 | 56.384 | d15 | air |  |
| 16 | -30.12 | 1.7 | 1.8061 / 40.9 | element 9 |
| 17 | 35.77 | 3.25 | 1.84666 / 23.8 | element 10 |
| 18 | -12743.994 | d18 | air |  |
| 19 | infinity | 3.03 | air | stop |
| 20 | -403.202 | 4.87 | 1.62041 / 60.3 | element 11 |
| 21 | -37.945 | 0.19 | air |  |
| 22 | 53.552 | 7.91 | 1.48749 / 70.2 | element 12 |
| 23 | -28.176 | 2.5 | 1.883 / 40.8 | element 13 |
| 24 | -54.394 | 36.5 | air |  |
| 25 | -80.496 | 5.32 | 1.62588 / 35.7 | element 14 |
| 26 | -33.779 | 3 | air |  |
| 27 | 716.64 | 7.38 | 1.51742 / 52.4 | element 15 |
| 28 | -24.244 | 1.2 | 1.883 / 40.8 | element 16 |
| 29 | -92.033 | 1.1 | air |  |
| 30 | 41.242 | 6.97 | 1.497 / 81.5 | element 17 |
| 31 | -30.402 | 1.2 | 1.883 / 40.8 | element 18 |
| 32 | 72.269 | 0.48 | air |  |
| 33 | 43.485 | 6.2 | 1.497 / 81.5 | element 19 |
| 34 | -38.534 | 4 | air |  |
| 35 | infinity | 33 | 1.60859 / 46.4 |  |
| 36 | infinity | 13.2 | 1.5168 / 64.2 |  |
| 37 | infinity | 6.78 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.78 | mm | 0.0271 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.91 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 144.5 | mm | 0.578 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.78 | mm | 0.0722 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 2.18 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 5.06652): the printed height is that without distortion.
