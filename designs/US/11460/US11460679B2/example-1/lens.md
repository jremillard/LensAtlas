# Wide-angle lens, 5 elements, 1.08 mm, f/2

- lens: US11460679B2/example-1
- source: US11460679B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.08
- f_number: 2
- half_field_deg: 103.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 6 aspheric surfaces. The focal length is 1.08 mm at f/2, with a half field of 103.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 103.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.9473 | 1.3948 | 1.773 / 49.61 | element 1 |
| 2 | 2.3756 | 2.5027 | air |  |
| 3 | 28 | 0.7 | 1.535 / 56.11 | element 2, asphere |
| 4 | 1.5666 | 0.7921 | air | asphere |
| 5 | 30 | 1.0696 | 1.921 / 23.95 | element 3 |
| 6 | -4.63 | 1.2183 | air |  |
| 7 | infinity | 0.5329 | air | stop |
| 8 | 2.5433 | 1.3537 | 1.535 / 56.11 | element 4, asphere |
| 9 | -1.0271 | 0.0574 | air | asphere |
| 10 | -0.8533 | 0.4 | 1.661 / 20.37 | element 5, asphere |
| 11 | -1.5567 | 0.2 | air | asphere |
| 12 | infinity | 0.61 | 1.517 / 64.17 |  |
| 13 | infinity | 2.0724 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.184689E-02 | 7.060004E-03 | -1.015862E-03 | -9.389348E-05 | 5.556759E-05 | -5.239444E-06 | 0 |
| 4 | 0 | -5.726524E-02 | 9.18317E-03 | -3.780539E-02 | 5.539706E-02 | -4.48354E-02 | 1.755587E-02 | -2.770964E-03 |
| 8 | 0 | -1.579708E-02 | 8.343853E-02 | -2.701603E-01 | 3.816636E-01 | -3.037554E-01 | 1.148534E-01 | -1.531802E-02 |
| 9 | -0.5 | 1.950291E-01 | -1.188862E-01 | 1.213196E-01 | -5.122357E-02 | 1.747603E-03 | 3.586992E-03 | 0 |
| 10 | -0.945 | 2.371644E-01 | -2.059529E-01 | 3.070683E-01 | -2.391139E-01 | 9.720229E-02 | -1.630792E-02 | 0 |
| 11 | -0.7536689 | 1.052116E-01 | -1.573902E-02 | -3.855032E-03 | 7.793506E-02 | -9.097115E-02 | 4.515388E-02 | -8.611452E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.08 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 1.85 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
