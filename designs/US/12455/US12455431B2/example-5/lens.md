# Wide-angle lens, 8 elements, 7.557 mm, f/2.88

- lens: US12455431B2/example-5
- source: US12455431B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.557
- f_number: 2.88
- half_field_deg: 46.25
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image capturing
apparatus including the same". It has 8 elements and 5 aspheric surfaces. The focal length is 7.557
mm at f/2.88, with a half field of 46.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.247 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.472 | 0.4 | 1.497 / 81.6 | element 1 |
| 2 | 3.164 | 3.39 | air |  |
| 3 | -5.114 | 0.35 | 1.59551 / 39.2 | element 2 |
| 4 | 7.737 | 1.53 | 1.883 / 40.8 | element 3 |
| 5 | -7.814 | 0.96 | air |  |
| 6 | infinity | 1.02 | air | stop |
| 7 | 7.875 | 2.63 | 1.59201 / 67 | element 4, asphere |
| 8 | -18.641 | 0.42 | air | asphere |
| 9 | -30.537 | 0.35 | 1.75211 / 25 | element 5 |
| 10 | 8.499 | 1.27 | 1.85135 / 40.1 | element 6 |
| 11 | -24.696 | 1.7 | air | asphere |
| 12 | -52.424 | 0.4 | 1.86966 / 20 | element 7 |
| 13 | 24.787 | 2.79 | air |  |
| 14 | 35.85 | 2.17 | 1.6356 / 23.9 | element 8, asphere |
| 15 | -40.892 | 0.5 | air | asphere |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.71 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2.08566E-04 | 3.53007E-06 | -2.76678E-07 | 0 |
| 8 | 0 | -2.16111E-03 | 7.84238E-05 | -8.06643E-07 | 0 |
| 11 | 0 | 2.63801E-03 | -1.9292E-05 | 0 | 0 |
| 14 | 0 | 6.847E-04 | -1.65324E-05 | 1.74589E-07 | 0 |
| 15 | 0 | 5.07011E-04 | -6.54251E-06 | -1.5052E-07 | 3.0517E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.557 | mm | 0.0302 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.07 | mm | 0.0123 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.247 deg | 6.47 | mm | 0.129 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
