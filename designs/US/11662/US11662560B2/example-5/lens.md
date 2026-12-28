# Zoom lens, 7 elements, 18.53 to 43.65 mm, f/4.56 to 6.5

- lens: US11662560B2/example-5
- source: US11662560B2
- example: Numerical Example 5, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.53 to 43.65
- f_number: 4.56 to 6.5
- half_field_deg: 33.79 to 17.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 4 aspheric surfaces. The focal length is 18.53 to 43.65 mm at f/4.56 to 6.5, with a
half field of 33.79 to 17.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 18.53 | 4.56 | 33.79 | 31.48 | 1.56 | 29.46 |
| 2 | 27 | 5.23 | 26.84 | 15.36 | 1.59 | 36.42 |
| 3 | 43.65 | 6.5 | 17.38 | 1.5 | 1.93 | 48.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.059 | 1 | 1.63854 / 55.4 | element 1 |
| 2 | 14.114 | 7.33 | air |  |
| 3 | -1000 | 1.7 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 51.376 | 0.4 | air | asphere |
| 5 | 49.503 | 1.99 | 1.84666 / 23.8 | element 3 |
| 6 | 177.062 | d6 | air |  |
| 7 | 127.256 | 1.73 | 1.6779 / 55.3 | element 4 |
| 8 | -47.359 | 1 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 17.235 | 2.61 | 1.804 / 46.6 | element 5 |
| 11 | 358.823 | d11 | air |  |
| 12 | -117.524 | 0.7 | 1.84666 / 23.8 | element 6 |
| 13 | 21.736 | 7.12 | air |  |
| 14 | -221.529 | 2.41 | 1.5311 / 55.9 | element 7, asphere |
| 15 | -28.819 | d15 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.24978E-04 | 2.71294E-07 | 1.41979E-09 | -9.72356E-12 |
| 4 | 0 | -1.37193E-04 | 3.71703E-07 | 7.25801E-10 | -7.69387E-12 |
| 14 | 0 | 4.49135E-05 | 1.5468E-06 | -2.3502E-08 | 2.91319E-10 |
| 15 | 0 | 7.57248E-05 | 1.14052E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.53 | mm | 0.0741 | printed | TABLE-US-00018 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 29.46 | mm | 0.118 | printed | TABLE-US-00018 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.79 deg, position 1 | 12.4 | mm | 0.248 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 27 | mm | 0.108 | printed | TABLE-US-00018 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.42 | mm | 0.146 | printed | TABLE-US-00018 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.84 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 43.65 | mm | 0.175 | printed | TABLE-US-00018 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.75 | mm | 0.195 | printed | TABLE-US-00018 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.38 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful values** `ih_1` (calculated 11.0394), `ih_2` (calculated 13.0739): the printed height
  is that without distortion.
