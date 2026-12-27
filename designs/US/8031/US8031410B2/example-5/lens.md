# Zoom lens, 7 elements, 4.49 to 21.56 mm, f/2.49 to 6

- lens: US8031410B2/example-5
- source: US8031410B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.49 to 21.56
- f_number: 2.49 to 6
- half_field_deg: 45.41 to 9.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 7 aspheric surfaces. The focal length is 4.49 to 21.56 mm at
f/2.49 to 6, with a half field of 45.41 to 9.63 degrees. The table gives 3 positions.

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
| 1 | 4.49 | 2.49 | 45.405 | 20.19 | 3.13 | 3.27 |
| 2 | 9.8 | 3.57 | 20.915 | 7.37 | 9.32 | 3.1 |
| 3 | 21.56 | 6 | 9.63 | 1.5 | 22.49 | 2.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -52.328 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.292 | 1.8 | air | asphere |
| 3 | 11.208 | 1.9 | 2.0196 / 21.5 | element 2, asphere |
| 4 | 32.675 | d4 | air | asphere |
| 5 | infinity | 0.3 | air | stop |
| 6 | 5.848 | 1.8 | 1.6779 / 50.72 | element 3, asphere |
| 7 | -116.074 | 0.3 | air | asphere |
| 8 | 8.654 | 1.75 | 1.7725 / 49.6 | element 4 |
| 9 | -10.43 | 0.6 | 1.90366 / 31.32 | element 5 |
| 10 | 4.37 | 0.8 | air |  |
| 11 | 14.178 | 1.1 | 1.531 / 55.6 | element 6 |
| 12 | -58.55 | d12 | air |  |
| 13 | 73.671 | 1.8 | 1.85135 / 40.1 | element 7 |
| 14 | -20.517 | d14 | air | asphere |
| 15 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.4 | 1.517 / 64.2 |  |
| 18 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.99446E-05 | -9.63628E-07 | 2.04237E-10 | 0 |
| 2 | -3.135 | 5.89117E-04 | 8.42873E-06 | -2.01401E-07 | 4.25352E-10 |
| 3 | 0 | -6.52342E-04 | 2.15344E-05 | -2.39305E-07 | 0 |
| 4 | 0 | -4.06555E-04 | 1.37777E-05 | -1.79159E-07 | 0 |
| 6 | 0.182 | -4.09857E-04 | 7.08265E-05 | -9.43953E-06 | 7.546E-07 |
| 7 | 0 | 2.84443E-04 | 9.4519E-05 | -1.26285E-05 | 1.16903E-06 |
| 14 | 0 | 4.4709E-04 | -1.15034E-05 | 1.76973E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49 | mm | 0.018 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.56 | mm | 0.0182 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.405 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.38 | mm | 0.0175 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 21.56 | mm | 0.0862 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.88 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 5.00235). The
  patent means something else, or the number was misread.
