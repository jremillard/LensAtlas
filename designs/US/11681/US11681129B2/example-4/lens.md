# Zoom lens, 9 elements, 3.42 to 8.56 mm, f/2.27 to 3.5

- lens: US11681129B2/example-4
- source: US11681129B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.42 to 8.56
- f_number: 2.27 to 3.5
- half_field_deg: 43.43 to 20.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, lens apparatus, and image pickup
apparatus". It has 9 elements with spherical surfaces only. The focal length is 3.42 to 8.56 mm at
f/2.27 to 3.5, with a half field of 43.43 to 20.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d18 |
|---|---|---|---|---|---|
| 1 | 3.42 | 2.27 | 43.43 | 11.07 | 5.33 |
| 2 | 5.99 | 2.86 | 28.41 | 4.02 | 8.34 |
| 3 | 8.56 | 3.5 | 20.74 | 1.2 | 11.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.31 | 0.6 | 1.90366 / 31.3 | element 1 |
| 2 | 5.881 | 2.41 | air |  |
| 3 | -25.859 | 0.5 | 1.6968 / 55.5 | element 2 |
| 4 | 11.897 | 0.86 | air |  |
| 5 | 12.166 | 1.76 | 1.92286 / 18.9 | element 3 |
| 6 | 240.196 | d6 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 10.211 | 1.98 | 1.497 / 81.5 | element 4 |
| 9 | -12.724 | 0.2 | air |  |
| 10 | -7.974 | 0.4 | 1.6727 / 32.1 | element 5 |
| 11 | -21.519 | 0.72 | air |  |
| 12 | 9.888 | 1.8 | 1.497 / 81.5 | element 6 |
| 13 | -19.716 | 0.15 | air |  |
| 14 | 7.197 | 2.47 | 1.84666 / 23.8 | element 7 |
| 15 | 4.497 | 0.34 | air |  |
| 16 | 10.251 | 2.5 | 1.62041 / 60.3 | element 8 |
| 17 | -3.748 | 0.5 | 1.90525 / 35 | element 9 |
| 18 | -11.434 | d18 | air |  |
| 19 | infinity | 0.8 | 1.52 / 61.4 |  |
| 20 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.42 | mm | 0.0137 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.36 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.43 deg, position 1 | 3.24 | mm | 0.0648 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 5.99 | mm | 0.024 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.36 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.41 deg, position 2 | 3.24 | mm | 0.0648 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 8.56 | mm | 0.0342 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.36 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 20.74 deg, position 3 | 3.24 | mm | 0.0648 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 0.344551): printed BF 0.36 is the fixed last spacing;
  paraxial image is 0.3446.
- **Doubtful values** `ih_1` (calculated 2.47492), `ih_2` (calculated 2.95047), `ih_3` (calculated
  3.10065): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 0.337665): printed BF 0.36 is the fixed last spacing;
  paraxial image is 0.3377.
- **Doubtful value** `bf_3` (calculated 0.32678): printed BF 0.36 is the fixed last spacing;
  paraxial image is 0.3268.
