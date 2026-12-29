# Camera lens, 6 elements, 4.44 mm

- lens: US9453988B2/example-16
- source: US9453988B2
- example: Example 16, TABLE-US-00016 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: 1.6
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 7 aspheric surfaces. The focal length is 4.44 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.9928 | 0.9 | 1.755 / 52.3 | element 1 |
| 2 | 3.3988 | 2.96789 | air |  |
| 3 | 10.3382 | 3.55001 | 1.83481 / 42.7 | element 2 |
| 4 | -6.973 | -0.1 | air |  |
| 5 | infinity | 1.34748 | air | stop |
| 6 | -99.9998 | 0.695 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 3.6176 | 0.5 | air | asphere |
| 8 | 13.4972 | 2.1 | 1.53114 / 55.4 | element 4, asphere |
| 9 | -4.2196 | 0.18 | air | asphere |
| 10 | 6.5268 | 2.25176 | 1.53114 / 55.4 | element 5, asphere |
| 11 | -14.9943 | 0.80671 | air | asphere |
| 12 | -7.8118 | 0.7 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.85953 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 1.5964733E-02 | -6.3085125E-02 | 2.4196158E-02 | -2.619202E-03 | -8.7978365E-05 | 1.0847608E-05 | 0 |
| 7 | -1 | -1.6724999E-03 | -2.9725092E-02 | -1.1728886E-02 | 2.0269519E-02 | -7.4422027E-03 | 8.25392E-04 | 7.7273291E-05 |
| 8 | 0 | 0 | 3.8856805E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 7.7692601E-03 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | 1.7651962E-03 | -1.3601092E-03 | 5.7383139E-03 | -3.5339743E-03 | 9.007873E-04 | -7.661079E-05 | 0 |
| 11 | 0 | 7.1038403E-03 | -2.147648E-02 | 1.3957046E-02 | -5.3293377E-03 | 1.1965807E-03 | -9.987542E-05 | 0 |
| 12 | -1 | -2.523596E-02 | 3.5222796E-02 | -3.5415311E-02 | 1.7481625E-02 | -4.3801543E-03 | 4.4249238E-04 | 0 |

| surface | A10 |
|---|---|
| 6 | 0 |
| 7 | -1.4400348E-05 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
