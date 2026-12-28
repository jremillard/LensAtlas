# Zoom lens, 15 elements, 56.8 to 241.32 mm, f/4.16 to 5.88

- lens: US9253382B2/example-3
- source: US9253382B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.8 to 241.32
- f_number: 4.16 to 5.88
- half_field_deg: 13.52 to 3.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
15 elements with spherical surfaces only. The focal length is 56.8 to 241.32 mm at f/4.16 to 5.88,
with a half field of 13.52 to 3.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 56.8 | 4.16 | 13.52 | 5.87 | 24.92 | 19.96 | 4.1 | 11.86 | 38.57 |
| 2 | 135.16 | 5.18 | 5.77 | 43.27 | 11.82 | 13.68 | 3.4 | 12.56 | 57.95 |
| 3 | 241.32 | 5.88 | 3.24 | 60.87 | 1.5 | 16.56 | 2.05 | 13.91 | 65.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.708 | 4.54 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | 0.15 | air |  |
| 3 | 96.801 | 1.7 | 1.65412 / 39.7 | element 2 |
| 4 | 38.081 | 6.35 | 1.48749 / 70.2 | element 3 |
| 5 | 328.523 | d5 | air |  |
| 6 | -184.565 | 0.8 | 1.713 / 53.9 | element 4 |
| 7 | 19.233 | 2.61 | 1.80809 / 22.8 | element 5 |
| 8 | 43.17 | 2.06 | air |  |
| 9 | -40.963 | 0.8 | 1.804 / 46.6 | element 6 |
| 10 | 66857.597 | d10 | air |  |
| 11 | 156.448 | 2.88 | 1.804 / 46.6 | element 7 |
| 12 | -53.274 | 2.84 | air |  |
| 13 | 30.717 | 5.21 | 1.497 / 81.5 | element 8 |
| 14 | -48.144 | 1.12 | 1.90366 / 31.3 | element 9 |
| 15 | 127.403 | 2.65 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -85.617 | 1 | 1.8061 / 33.3 | element 10 |
| 18 | 39.709 | 0.36 | air |  |
| 19 | 57.007 | 3.21 | 1.72916 / 54.7 | element 11 |
| 20 | -41.442 | 0.1 | air |  |
| 21 | 28.396 | 3.21 | 1.65844 / 50.9 | element 12 |
| 22 | 267.012 | d22 | air |  |
| 23 | -115.808 | 1.56 | 1.76182 / 26.5 | element 13 |
| 24 | -39.33 | 2.16 | air |  |
| 25 | -39.123 | 0.7 | 1.6968 / 55.5 | element 14 |
| 26 | 28.866 | d26 | air |  |
| 27 | 46.017 | 2.6 | 1.54072 / 47.2 | element 15 |
| 28 | 131.738 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.8 | mm | 0.227 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.57 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.52 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 135.16 | mm | 0.541 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.95 | mm | 0.232 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.77 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 241.32 | mm | 0.965 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.38 | mm | 0.262 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.24 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 13.3382): the printed height is that without distortion.
