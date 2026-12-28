# Zoom lens, 9 elements, 4.49 to 25.9 mm, f/3.2 to 6

- lens: US8432623B2/example-7
- source: US8432623B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.49 to 25.9
- f_number: 3.2 to 6
- half_field_deg: 45.52 to 8.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus using the
same". It has 9 elements and 7 aspheric surfaces. The focal length is 4.49 to 25.9 mm at f/3.2 to 6,
with a half field of 45.52 to 8.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.49 | 3.2 | 45.515 | 21.55 | 0.79 | 2.92 | 2 |
| 2 | 11.5 | 5.23 | 17.7 | 5.9 | 3.1 | 8.4 | 2.39 |
| 3 | 25.9 | 6 | 8.025 | 0.75 | 12.93 | 15.57 | 2.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.329 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.96 | 2.11 | air | asphere |
| 3 | 12.021 | 1.9 | 2.0017 / 20.64 | element 2, asphere |
| 4 | 40.952 | d4 | air | asphere |
| 5 | 21.546 | 1.4 | 1.51823 / 58.9 | element 3, asphere |
| 6 | -183.546 | 1 | 1.497 / 81.54 | element 4 |
| 7 | -80.587 | 0.1 | air | asphere |
| 8 | 9.967 | 2.5 | 1.497 / 81.54 | element 5 |
| 9 | -12.102 | 0.1 | air |  |
| 10 | infinity | 0 | air | stop |
| 11 | 6.46 | 1.9 | 1.78339 / 43.13 | element 6 |
| 12 | 234.538 | 0.55 | 2.0033 / 28.27 | element 7 |
| 13 | 4.331 | 1.65 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | 980 | 0.7 | 1.51633 / 64.14 | element 8 |
| 16 | -498.41 | d16 | air |  |
| 17 | -60.001 | 1.7 | 1.85135 / 40.1 | element 9 |
| 18 | -10.778 | d18 | air | asphere |
| 19 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.5147E-04 | -3.25497E-06 | 7.3068E-09 | 0 |
| 2 | -1.885 | 3.00354E-04 | 1.10845E-05 | -9.85947E-08 | -1.23962E-09 |
| 3 | 0 | -2.52283E-04 | 2.36083E-06 | 1.29035E-08 | 0 |
| 4 | 0 | -7.59241E-05 | -5.7273E-07 | 1.06666E-08 | 0 |
| 5 | 0 | -5.39083E-04 | -9.86756E-06 | 3.68451E-07 | 0 |
| 7 | 0 | -1.36352E-04 | -5.62108E-06 | 4.58369E-07 | 0 |
| 18 | 0 | 6.44682E-04 | -1.59264E-05 | 5.12936E-07 | -9.03081E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49 | mm | 0.018 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.51 | mm | 0.014 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.515 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.89 | mm | 0.0156 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.7 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 25.9 | mm | 0.104 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.6 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.025 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
