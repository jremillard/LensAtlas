# Wide-angle lens, 6 elements, 5.327 mm, f/1.6

- lens: US11703666B2/embodiment-5
- source: US11703666B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.327
- f_number: 1.6
- half_field_deg: 59.27
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TAMRON CO., LTD. from the patent "Imaging lens and imaging device". It has 6
elements and 4 aspheric surfaces. The focal length is 5.327 mm at f/1.6, with a half field of 59.27
degrees.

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
- Half field: 59.27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.436 | 0.7 | 1.8478 / 40.12 | element 1, asphere |
| 2 | 3.351 | 1.75 | air | asphere |
| 3 | -10.981 | 4.8 | 1.8081 / 22.76 | element 2 |
| 4 | -8.073 | 0.15 | air |  |
| 5 | infinity | 1.84 | air | stop |
| 6 | 10.29 | 3.328 | 1.5925 / 66.92 | element 3, asphere |
| 7 | -6.867 | 0.15 | air | asphere |
| 8 | 52.377 | 2.55 | 1.7292 / 54.67 | element 4 |
| 9 | -7.854 | 0.7 | 1.7521 / 25.05 | element 5 |
| 10 | 7.307 | 2.613 | air |  |
| 11 | 8.864 | 4.8 | 1.618 / 63.41 | element 6 |
| 12 | -54.282 | 1.9 | air |  |
| 13 | infinity | 0.9 | 1.5163 / 64.15 |  |
| 14 | infinity | 0.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.6382 | -5.6239E-03 | 4.7467E-04 | -2.7748E-05 | 7.1321E-07 |
| 2 | -2.435 | 2.5196E-04 | 6.1177E-04 | -5.9906E-05 | 2.9538E-06 |
| 6 | 0 | -3.7188E-04 | 7.3101E-06 | -5.3021E-07 | 2.7372E-08 |
| 7 | 0 | 6.1847E-04 | 1.0525E-05 | -6.7956E-07 | 3.4378E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.3268 | mm | 0.0213 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.27 deg | 4.46 | mm | 0.0892 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
