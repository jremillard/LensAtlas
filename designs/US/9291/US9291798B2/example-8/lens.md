# Miniature camera lens, 6 elements, 6.913 mm, f/2.4

- lens: US9291798B2/example-8
- source: US9291798B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.913
- f_number: 2.4
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 6.913 mm at f/2.4, with a half field of 41.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 4.294 | 1.184 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 200 | 0.471 | air | asphere |
| 4 | -26.106 | 0.45 | 1.6142 / 25.58 | element 2, asphere |
| 5 | 7.243 | 0.187 | air | asphere |
| 6 | 6.633 | 0.813 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -49.555 | 0.704 | air | asphere |
| 8 | -3.935 | 1.409 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -1.943 | 0.045 | air | asphere |
| 10 | 11.832 | 0.799 | 1.6142 / 25.58 | element 5, asphere |
| 11 | 4.889 | 0.618 | air | asphere |
| 12 | 6.063 | 1.239 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.466 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.564 / 51.3 |  |
| 15 | infinity | 0.997 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.238E-03 | -6.062E-04 | 1.726E-04 | -1.519E-04 | 0 | 0 | 0 |
| 3 | 0 | -5.995E-03 | -3.635E-03 | 3.712E-04 | -2.456E-04 | 0 | 0 | 0 |
| 4 | 0 | -1.168E-02 | -3.051E-03 | 9.538E-06 | -2.696E-04 | 0 | 0 | 0 |
| 5 | 0 | -1.474E-02 | 2.514E-03 | -6.658E-04 | 1.943E-05 | 0 | 0 | 0 |
| 6 | 0 | -1.81E-02 | 2.488E-03 | -4.442E-04 | 4.679E-05 | 0 | 0 | 0 |
| 7 | 0 | -6.553E-03 | 4.182E-04 | -1.1E-04 | 3.6E-05 | 0 | 0 | 0 |
| 8 | 0 | -5.026E-03 | 3.086E-03 | -4.218E-05 | -1.427E-05 | 0 | 0 | 0 |
| 9 | -2.589 | -1.322E-02 | 1.712E-03 | -7.045E-05 | 5.363E-06 | 1.73E-06 | -1.92E-07 | 0 |
| 10 | 0 | 4.201E-03 | -1.337E-03 | 1.06E-04 | -6.562E-06 | 1.86E-07 | 0 | 0 |
| 11 | 0 | -4.963E-03 | -3.104E-04 | 2.256E-05 | -1.036E-06 | 2.383E-08 | -7.919E-11 | 0 |
| 12 | 0 | -1.318E-02 | 4.018E-04 | 8.378E-06 | -8.208E-07 | 1.535E-08 | 3.578E-10 | -1.367E-11 |
| 13 | -4.863 | -7.355E-03 | 4.555E-04 | -2.39E-05 | 8.323E-07 | -1.568E-08 | 1.173E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.913 | mm | 0.0277 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.4 deg | 5.992 | mm | 0.12 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
