# Zoom lens, 13 elements, 5.18 to 77.84 mm, f/3.07 to 5.72

- lens: US8724231B2/example-2
- source: US8724231B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 77.84
- f_number: 3.07 to 5.72
- half_field_deg: 33.59 to 2.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 13 elements and 4 aspheric surfaces. The focal length is 5.18 to 77.84 mm at
f/3.07 to 5.72, with a half field of 33.59 to 2.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d22 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.18 | 3.07 | 33.59 | 0.5 | 9.71 | 16.47 | 1.79 | 7.29 | 3.98 | 1.855161 |
| 2 | 25 | 4.33 | 7.83 | 11.63 | 1.54 | 6.55 | 11.71 | 2.43 | 8.9 | 1.858569 |
| 3 | 77.84 | 5.72 | 2.53 | 17.5 | 0.8 | 4.3 | 13.97 | 8.71 | 2.51 | 1.867768 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.288 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 20.047 | 4.76 | 1.497 / 81.5 | element 2 |
| 3 | 157.849 | 0.1 | air |  |
| 4 | 22.449 | 3.42 | 1.7725 / 49.6 | element 3 |
| 5 | 106.336 | d5 | air |  |
| 6 | 102.105 | 1.05 | 1.84954 / 40.1 | element 4 |
| 7 | 7.207 | 3.24 | air | asphere |
| 8 | -17.054 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 10.643 | 0.1 | air |  |
| 10 | 10.71 | 2.17 | 1.94595 / 18 | element 6 |
| 11 | -238.729 | d11 | air |  |
| 12 | -14.788 | 0.6 | 1.48749 / 70.2 | element 7 |
| 13 | -22.527 | 4.5 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 7.5 | 3.13 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -67.55 | 1 | air | asphere |
| 17 | infinity | 1 | air | stop |
| 18 | 12.503 | 0.6 | 1.84666 / 23.8 | element 9 |
| 19 | 8.424 | 1.27 | air |  |
| 20 | 10.57 | 4.08 | 1.58144 / 40.8 | element 10 |
| 21 | -4.614 | 0.6 | 1.8061 / 33.3 | element 11 |
| 22 | 69.938 | d22 | air |  |
| 23 | -17.595 | 0.7 | 1.7725 / 49.6 | element 12 |
| 24 | 46.227 | d24 | air |  |
| 25 | 10.257 | 3.89 | 1.48749 / 70.2 | element 13, asphere |
| 26 | -13.61 | d26 | air |  |
| 27 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.279987 | -5.35367E-05 | -4.45027E-06 | 1.59055E-08 | 1.04575E-09 |
| 15 | -0.105117 | 6.36084E-06 | -8.64819E-07 | 2.26861E-08 | 0 |
| 16 | -179.154 | 1.43988E-04 | 0 | 0 | 0 |
| 25 | 0 | -2.86643E-04 | 5.74087E-07 | -2.33846E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.84 | mm | 0.00736 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.59 deg, position 1 | 3.44 | mm | 0.0688 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.84 | mm | 0.0125 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.83 deg, position 2 | 3.44 | mm | 0.0688 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 77.84 | mm | 0.311 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.84 | mm | 0.0389 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.53 deg, position 3 | 3.44 | mm | 0.0688 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 1.85516): printed BF 1.84 is constant over zoom; the table's
  paraxial focus is 1.855.
- **Doubtful values** `ih_1` (calculated 3.05066), `ih_2` (calculated 3.35833): the printed height
  is that without distortion.
- **Doubtful value** `bf_2` (calculated 1.85857): printed BF 1.84 is constant over zoom; the table's
  paraxial focus is 1.859.
