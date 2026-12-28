# Zoom lens, 11 elements, 5.73 to 89.77 mm, f/3.5 to 5.49

- lens: US8724231B2/example-4
- source: US8724231B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.73 to 89.77
- f_number: 3.5 to 5.49
- half_field_deg: 31.43 to 2.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 6 aspheric surfaces. The focal length is 5.73 to 89.77 mm at
f/3.5 to 5.49, with a half field of 31.43 to 2.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.73 | 3.5 | 31.43 | 0.5 | 6.75 | 17.21 | 5.79 | 5.29 | 4.897793 |
| 2 | 22 | 4.59 | 9.04 | 10.5 | 5.1 | 6.55 | 6.6 | 15.21 | 4.902251 |
| 3 | 89.77 | 5.49 | 2.23 | 17.5 | 4.8 | 4.3 | 23.79 | 0.1 | 4.945353 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.269 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 26.489 | 5.05 | 1.497 / 81.5 | element 2 |
| 3 | -76.755 | 0.1 | air |  |
| 4 | 21.031 | 3.33 | 1.7725 / 49.6 | element 3 |
| 5 | 75.809 | d5 | air |  |
| 6 | -46.672 | 1.05 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 13.268 | 2.42 | air | asphere |
| 8 | -8.325 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 8.584 | 0.1 | air |  |
| 10 | 9.151 | 1.9 | 1.94595 / 18 | element 6 |
| 11 | -84.808 | d11 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 6.467 | 4 | 1.51633 / 64.1 | element 7, asphere |
| 14 | -21.838 | 1 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 89.305 | 0.6 | 1.85026 / 32.3 | element 8 |
| 17 | 6.084 | 1.09 | air |  |
| 18 | 7.546 | 3.64 | 1.51742 / 52.4 | element 9 |
| 19 | -7.668 | 0.6 | 1.883 / 40.8 | element 10 |
| 20 | -22.132 | d20 | air | asphere |
| 21 | 19.312 | 2.83 | 1.48749 / 70.2 | element 11, asphere |
| 22 | -43.947 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.27484E-04 | 1.69367E-05 | -3.96934E-07 | 3.67104E-09 |
| 7 | -1.79858 | 1.66303E-04 | 2.60989E-05 | 3.77154E-08 | 1.84548E-08 |
| 13 | -0.556364 | -5.59307E-05 | 6.34812E-07 | -1.11004E-08 | 0 |
| 14 | 0 | 1.38992E-04 | 0 | 0 | 0 |
| 20 | -4.82233 | 3.65336E-05 | 7.10381E-06 | -3.92807E-07 | 1.65954E-08 |
| 21 | 0 | 6.02068E-05 | -1.64175E-06 | 3.06501E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.73 | mm | 0.0229 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.89 | mm | 0.0196 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.43 deg, position 1 | 3.5 | mm | 0.07 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.89 | mm | 0.0196 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.04 deg, position 2 | 3.5 | mm | 0.07 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 89.77 | mm | 0.359 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.89 | mm | 0.0449 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.23 deg, position 3 | 3.5 | mm | 0.07 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.10744): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 4.94535): printed BF 4.89 is constant over zoom; the table's
  paraxial focus is 4.945.
