# Zoom lens, 7 elements, 4.27 to 20.486 mm, f/2.45 to 6.21

- lens: US9182575B2/embodiment-8
- source: US9182575B2
- example: Embodiment 8, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.27 to 20.486
- f_number: 2.45 to 6.21
- half_field_deg: 41.68 to 10.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 7 elements and 3 aspheric surfaces. The focal length is
4.27 to 20.486 mm at f/2.45 to 6.21, with a half field of 41.68 to 10.01 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.27 | 2.44803 | 41.6796 | 12.3267 | 2.0724 | 4.1921 | 1.033598 |
| 2 | 10.4414 | 3.71028 | 19.6031 | 2.5746 | 7.8501 | 5.6399 | 1.040405 |
| 3 | 20.4858 | 6.2065 | 10.0133 | 0.15 | 23.0014 | 1.49 | 1.029147 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.35 | 0.1 | 1.883 / 40.8 | element 1, asphere |
| 2 | 4.634 | 1.801 | air | asphere |
| 3 | 7.028 | 0.892 | 1.92287 / 18.9 | element 2 |
| 4 | 11.213 | d4 | air |  |
| 5 | 4.233 | 2 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 9.101 | 0.5 | 1.64769 / 33.8 | element 4 |
| 7 | 3.65 | 0.48 | air |  |
| 8 | 8.196 | 0.5 | 1.76183 / 26.5 | element 5 |
| 9 | 4.031 | 2 | 1.60311 / 60.6 | element 6 |
| 10 | -11.565 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 35.71 | 0.535 | 1.60311 / 60.6 | element 7 |
| 13 | -38.289 | d13 | air |  |
| 14 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.22751E-04 | -5.57619E-06 | 5.24555E-08 | 7.84525E-10 | 2.86538E-11 | 3.52576E-13 | -2.47398E-14 |
| 2 | -1.47289 | 1.49495E-03 | 1.6346E-06 | 2.30658E-07 | 3.22245E-09 | 1.59094E-11 | 4.57897E-12 | 9.80534E-13 |
| 5 | -0.391335 | -1.31856E-04 | 1.04723E-05 | -2.19704E-07 | -1.31946E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.27 | mm | 0.0171 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.0336 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6796 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 10.4414 | mm | 0.0418 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.04041 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.6031 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 20.4858 | mm | 0.0819 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.02915 | mm | 0.0102 | printed | TABLE-US-00023 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.0133 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
