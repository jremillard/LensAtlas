# Camera lens, 13 elements, 10.377 mm, f/2.03

- lens: US7390098B2/table-3
- source: US7390098B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.377
- f_number: 2.03
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens, and
projection display apparatus and rear projection display apparatus using the projection lens". It
has 13 elements and 2 aspheric surfaces. The focal length is 10.377 mm at f/2.03, with a half field
of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.734 | 3.8 | 1.49015 / 57.2 | element 1, asphere |
| 2 | 32.175 | 21.641 | air | asphere |
| 3 | -192.835 | 2 | 1.62041 / 60.3 | element 2 |
| 4 | 24.846 | 68 | air |  |
| 5 | 70.074 | 3 | 1.80609 / 33.3 | element 3 |
| 6 | 423.73 | 1.8 | air |  |
| 7 | -59.297 | 2 | 1.6968 / 55.5 | element 4 |
| 8 | 42.668 | 5.5 | 1.64769 / 33.8 | element 5 |
| 9 | -285.827 | 6 | air |  |
| 10 | 36.773 | 3.5 | 1.62004 / 36.3 | element 6 |
| 11 | 128.435 | 3.5 | air |  |
| 12 | infinity | 15.946 | air | stop |
| 13 | 83.795 | 2 | 1.834 / 37.3 | element 7 |
| 14 | 36.728 | 1.5 | air |  |
| 15 | 82.024 | 4.3 | 1.497 / 81.6 | element 8 |
| 16 | -76.736 | 0.3 | air |  |
| 17 | 46.611 | 7.2 | 1.497 / 81.6 | element 9 |
| 18 | -25.532 | 2 | 1.80609 / 33.3 | element 10 |
| 19 | 111.738 | 0.8 | air |  |
| 20 | 210.224 | 4.3 | 1.497 / 81.6 | element 11 |
| 21 | -138.279 | 0.3 | air |  |
| 22 | 59.664 | 7 | 1.497 / 81.6 | element 12 |
| 23 | -58.356 | 31 | air |  |
| 24 | 65 | 5 | 1.834 / 37.3 | element 13 |
| 25 | infinity | 16.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -75.07691 | 4.5764E-06 | 2.15349E-12 | -7.14138E-13 | 3.70308E-16 |
| 2 | -1.01734 | -4.89142E-06 | 1.3694E-08 | -1.45652E-11 | 4.28218E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.377 | mm | 0.0415 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Corrected misprint:** the conic constant K of surface 1 is -75.07691, not 75.07691; the sign is
  wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of the field
  are now 25, 20, 37, 112 micrometers (rms radius); with the printed value they are 29, no light, no
  light, no light. No other single wrong digit, sign or power of ten in the table does as well, and
  the printed focal lengths don't depend on this value. In all the other examples of the patent this
  constant is negative.
