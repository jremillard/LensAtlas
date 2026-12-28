# Miniature camera lens, 4 elements, 5.21 mm, f/2.88

- lens: US7755854B2/example-9
- source: US7755854B2
- example: Example 9, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.21
- f_number: 2.88
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 5.21 mm at f/2.88, with a half field of 34.4 degrees.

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
- Half field: 34.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.994 | 1.29 | 1.58913 / 61.2 | element 1, asphere |
| 3 | -1.984 | 0.07 | air | asphere |
| 4 | -4.182 | 0.5 | 1.68893 / 31.2 | element 2, asphere |
| 5 | 3.676 | 0.65 | air | asphere |
| 6 | -3.384 | 1.25 | 1.5318 / 56 | element 3, asphere |
| 7 | -1.235 | 0.25 | air | asphere |
| 8 | -10.853 | 0.78 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.635 | 0.6 | air | asphere |
| 10 | infinity | 0.1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.922669 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.7618 | -1.4002E-02 | -3.4891E-03 | -1.7409E-02 | 0 | 0 |
| 3 | 0.70399 | 1.6653E-02 | -3.0379E-03 | 8.2145E-04 | 0 | 0 |
| 4 | -6.389 | -3.735E-02 | 1.9581E-02 | 3.8107E-03 | 0 | 0 |
| 5 | -3.1997 | -2.1605E-02 | 2.0153E-02 | -7.9627E-03 | 2.5058E-03 | 0 |
| 6 | 5.0346 | 8.9349E-03 | -1.2774E-03 | 4.2654E-03 | -2.3224E-03 | 0 |
| 7 | -3.106 | -3.0042E-02 | 8.2299E-03 | -2.7943E-04 | 4.2113E-04 | -5.6549E-05 |
| 8 | 8.5628 | -2.504E-02 | 5.0453E-03 | 6.1929E-05 | -6.0888E-05 | 3.3656E-06 |
| 9 | -8.962 | -2.8208E-02 | 4.2876E-03 | -5.4084E-04 | 3.4845E-05 | -8.597E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.21 | mm | 0.0208 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.92 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.4 deg | 3.565 | mm | 0.0713 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
