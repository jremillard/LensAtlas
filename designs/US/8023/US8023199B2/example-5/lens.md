# Zoom lens, 7 elements, 4.49 to 21.56 mm, f/3.5 to 6

- lens: US8023199B2/example-5
- source: US8023199B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.49 to 21.56
- f_number: 3.5 to 6
- half_field_deg: 46.97 to 10.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 5 aspheric surfaces. The focal length is 4.49 to 21.56 mm at f/3.5
to 6, with a half field of 46.97 to 10.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.49 | 3.5 | 46.965 | 18.08 | 2.43 | 2.78 |
| 2 | 9.9 | 4.97 | 21.715 | 5.87 | 6.31 | 4.3 |
| 3 | 21.56 | 6 | 10.125 | 1.5 | 19.81 | 2.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.169 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.38 | 1.8 | air | asphere |
| 3 | 11.481 | 1.9 | 2.0017 / 20.6 | element 2 |
| 4 | 36.652 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 5.519 | 2 | 1.76802 / 49.24 | element 3, asphere |
| 7 | -387.323 | 0.1 | air | asphere |
| 8 | 6.944 | 1.75 | 1.65838 / 59.27 | element 4 |
| 9 | -8 | 0.6 | 1.90366 / 31.32 | element 5 |
| 10 | 3.722 | 0.6 | air |  |
| 11 | 6.018 | 1.1 | 1.54975 / 48.94 | element 6, asphere |
| 12 | 15.865 | d12 | air |  |
| 13 | 50 | 1.8 | 1.85135 / 40.1 | element 7 |
| 14 | -30.573 | d14 | air |  |
| 15 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.65723E-04 | -6.75729E-06 | 3.00586E-08 | 0 |
| 2 | -3.135 | 1.50232E-03 | -4.04704E-06 | -3.75924E-07 | 2.652E-09 |
| 6 | -0.152 | -2.70882E-04 | 3.16426E-05 | -5.34649E-06 | 7.546E-07 |
| 7 | 0 | -2.97122E-04 | 4.7356E-05 | -4.89964E-06 | 1.14175E-06 |
| 11 | 0 | -1.68514E-03 | 3.50142E-05 | 5.59533E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49 | mm | 0.018 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.07 | mm | 0.0163 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.965 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.59 | mm | 0.0224 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 21.56 | mm | 0.0862 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.27 | mm | 0.0171 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 5.18195). The patent means something else, or the number was misread.
