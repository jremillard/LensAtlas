# Wide-angle lens, 7 elements, 1.344 mm, f/1.8

- lens: US11199686B2/embodiment-3
- source: US11199686B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.344
- f_number: 1.8
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Wide-angle lens and
panoramic imaging system including seven lenses of -++-++ refractive powers and a reflective
element". It has 7 elements and 4 aspheric surfaces. The focal length is 1.344 mm at f/1.8, with a
half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.246 | 1.377 | 1.755 / 52.3 | element 1 |
| 2 | 5.17 | 3.484 | air |  |
| 3 | 30.811 | 0.517 | 1.755 / 52.3 | element 2 |
| 4 | 3.27 | 2.236 | air |  |
| 5 | infinity | 6.457 | 1.922 / 20.8 |  |
| 6 | infinity | 0.833 | air |  |
| 7 | -8.807 | 1.193 | 1.697 / 55.5 | element 3 |
| 8 | -4.975 | 0.087 | air |  |
| 9 | 4.408 | 1.325 | 1.743 / 49.3 | element 4, asphere |
| 10 | 41.63 | 0.398 | air | asphere |
| 11 | infinity | 1.563 | air | stop |
| 12 | -6.997 | 0.554 | 1.805 / 25.5 | element 5 |
| 13 | 2.733 | 1.923 | 1.755 / 52.3 | element 6 |
| 14 | -6.488 | 0.096 | air |  |
| 15 | 5.286 | 1.388 | 1.619 / 63.9 | element 7, asphere |
| 16 | -80.176 | 0.775 | air | asphere |
| 17 | infinity | 0.3 | 1.517 / 64.2 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.5 | 1.517 / 64.2 |  |
| 20 | infinity | 0.525 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.728 | 1.04E-03 | 9.09E-06 | 8.23E-06 | 9.81E-07 |
| 10 | 35.5 | 9.4E-04 | -1.54E-04 | 5.54E-05 | -3.67E-06 |
| 15 | 0.0425 | -3.12E-03 | -2.29E-04 | -4.81E-05 | -3.43E-06 |
| 16 | 13.2 | -8.73E-04 | -1.62E-04 | -8.35E-05 | 4.76E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.344 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
