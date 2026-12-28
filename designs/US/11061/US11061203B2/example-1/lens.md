# Zoom lens, 12 elements, 12.16 to 47.44 mm, f/1.75 to 4.09

- lens: US11061203B2/example-1
- source: US11061203B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.16 to 47.44
- f_number: 1.75 to 4.09
- half_field_deg: 41.48 to 12.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus and
image pickup system including the zoom lens". It has 12 elements and 2 aspheric surfaces. The focal
length is 12.16 to 47.44 mm at f/1.75 to 4.09, with a half field of 41.48 to 12.77 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 12.16 | 1.75 | 41.48 | 46.87 | 2.71 | 3.68 | 7.46 |
| 2 | 23.45 | 2.92 | 24.63 | 24.97 | 11.27 | 21.85 | 2.63 |
| 3 | 47.44 | 4.09 | 12.77 | 3.07 | 38.58 | 15.61 | 3.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.34 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 20.274 | 12.65 | air |  |
| 3 | -36.422 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | infinity | 0.7 | air |  |
| 5 | 60.762 | 2.5 | 1.89286 / 20.4 | element 3 |
| 6 | 302.776 | d6 | air |  |
| 7 | infinity | 0.81 | air | stop |
| 8 | 44.891 | 6.6 | 1.58313 / 59.4 | element 4, asphere |
| 9 | -47.024 | 0.81 | air | asphere |
| 10 | 17.758 | 6 | 1.497 / 81.5 | element 5 |
| 11 | 771.057 | 1 | 1.51742 / 52.4 | element 6 |
| 12 | 15.71 | 3.45 | air |  |
| 13 | 74.624 | 0.9 | 1.90366 / 31.3 | element 7 |
| 14 | 22.377 | 5.3 | 1.497 / 81.5 | element 8 |
| 15 | -29.313 | d15 | air |  |
| 16 | -53.205 | 0.8 | 1.497 / 81.5 | element 9 |
| 17 | 42.356 | d17 | air |  |
| 18 | 23.122 | 6.8 | 1.83481 / 42.7 | element 10 |
| 19 | 122.738 | 1.2 | 1.68893 / 31.1 | element 11 |
| 20 | 16.917 | 1.79 | air |  |
| 21 | 23.562 | 6.3 | 1.497 / 81.5 | element 12 |
| 22 | -57.412 | d22 | air |  |
| 23 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 24 | infinity | 5.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -6.78351E-06 | -2.57399E-09 | 6.82474E-11 | -4.18054E-13 | 1.16584E-15 |
| 9 | 0 | 4.46895E-06 | -5.85355E-09 | 8.33723E-11 | -3.80119E-13 | 9.88314E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.16 | mm | 0.0486 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.6 | mm | 0.0544 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.48 deg, position 1 | 10.75 | mm | 0.215 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 23.45 | mm | 0.0938 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.77 | mm | 0.0351 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.63 deg, position 2 | 10.75 | mm | 0.215 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 47.44 | mm | 0.19 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.59 | mm | 0.0384 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.77 deg, position 3 | 10.75 | mm | 0.215 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 8.3074), `ih_2` (calculated 9.9402): the printed height is
  that without distortion.
