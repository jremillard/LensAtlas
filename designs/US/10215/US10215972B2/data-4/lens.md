# Zoom lens, 13 elements, 11.33 to 21.84 mm, f/4.1 to 5.72

- lens: US10215972B2/data-4
- source: US10215972B2
- example: Numerical Value Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.33 to 21.84
- f_number: 4.1 to 5.72
- half_field_deg: 50.33 to 32.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 11.33 to 21.84
mm at f/4.1 to 5.72, with a half field of 50.33 to 32.02 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d17 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 11.33 | 4.1 | 50.33 | 16.99 | 1.3 | 6.91 | 9 |
| 2 | 15.16 | 4.65 | 42.03 | 9.16 | 1.58 | 6.62 | 14.02 |
| 3 | 21.84 | 5.72 | 32.02 | 2.09 | 1.98 | 6.23 | 22.72 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.324 | 2 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 9.525 | 8.69 | air | asphere |
| 3 | -59 | 1.2 | 1.72916 / 54.7 | element 2 |
| 4 | 15 | 3.05 | air |  |
| 5 | 23 | 4.3 | 1.91082 / 35.3 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | -600 | 2.8 | 1.48749 / 70.2 | element 4 |
| 8 | -30 | 5.01 | air |  |
| 9 | infinity | 0.4 | air | stop |
| 10 | 10.803 | 3.42 | 1.58144 / 40.8 | element 5 |
| 11 | -17.862 | 0.8 | 1.883 / 40.8 | element 6 |
| 12 | 13.424 | 1.48 | air |  |
| 13 | 10.35 | 5.03 | 1.497 / 81.5 | element 7 |
| 14 | -18.253 | 1.48 | air |  |
| 15 | 32.518 | 3.47 | 1.48749 / 70.2 | element 8 |
| 16 | -7.42 | 1 | 1.85135 / 40.1 | element 9 |
| 17 | -32.761 | d17 | air | asphere |
| 18 | -615.834 | 1.67 | 1.8081 / 22.8 | element 10 |
| 19 | -34.549 | 0.6 | 1.738 / 32.3 | element 11 |
| 20 | 23.722 | d20 | air |  |
| 21 | 53.222 | 6.63 | 1.5927 / 35.3 | element 12 |
| 22 | -12.252 | 1.2 | 1.83481 / 42.7 | element 13 |
| 23 | -52.965 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.03598E-05 | -8.29581E-08 | 8.88357E-11 | 3.29148E-14 |
| 2 | -0.921567 | 9.0516E-05 | 5.39728E-08 | 6.59217E-09 | -4.28049E-11 |
| 17 | 0 | 7.8297E-05 | 1.64788E-07 | 3.15159E-08 | -2.78476E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.33 | mm | 0.0453 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 50.33 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15.16 | mm | 0.0606 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.02 | mm | 0.0561 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 42.03 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 21.84 | mm | 0.0874 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.72 | mm | 0.0909 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.02 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 13.0864): the printed height is that without distortion.
