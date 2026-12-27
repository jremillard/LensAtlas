# Wide-angle lens, 14 elements, 12.22 mm, f/1.28

- lens: US9958653B2/example-12
- source: US9958653B2
- example: Example 12, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.22
- f_number: 1.28
- half_field_deg: 46.22
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical
apparatus including the same". It has 14 elements and 5 aspheric surfaces. The focal length is 12.22
mm at f/1.28, with a half field of 46.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.215 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.722 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17.855 | 7.13 | air |  |
| 3 | 36.016 | 1.5 | 1.497 / 81.61 | element 2 |
| 4 | 15.632 | 4.52 | air |  |
| 5 | 18.581 | 1.5 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 11.935 | 1.94 | air | asphere |
| 7 | 24.6 | 7.59 | 2.001 / 29.13 | element 4 |
| 8 | -31.878 | 2.38 | 1.54814 / 45.79 | element 5 |
| 9 | 16.765 | 8.06 | air |  |
| 10 | -26.687 | 1.2 | 1.85478 / 24.8 | element 6 |
| 11 | 23.196 | 5.57 | 1.72 / 43.69 | element 7 |
| 12 | -32.692 | 0.8 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | 53.958 | 5.01 | 1.91082 / 35.25 | element 8 |
| 15 | -30.706 | 0.55 | air |  |
| 16 | 60.71 | 5.8 | 1.497 / 81.61 | element 9 |
| 17 | -19.901 | 1.2 | 2.001 / 29.13 | element 10 |
| 18 | -41.858 | 2.42 | air |  |
| 19 | -234.486 | 3.86 | 1.84666 / 23.78 | element 11 |
| 20 | -18.422 | 1.01 | 1.76182 / 26.52 | element 12 |
| 21 | 29.085 | 6.88 | air | asphere |
| 22 | 36.524 | 6.22 | 1.6935 / 53.21 | element 13, asphere |
| 23 | -19.09 | 0.41 | air | asphere |
| 24 | -51.703 | 2 | 1.84666 / 23.78 | element 14 |
| 25 | -133.252 | 11.37 | air |  |
| 26 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -8.59295E-05 | -1.94871E-08 | -6.46329E-11 |
| 6 | -0.634 | -8.64751E-05 | -1.30688E-07 | 3.4252E-10 |
| 21 | 0 | 1.79113E-05 | 3.98127E-08 | -9.48115E-11 |
| 22 | 0 | -3.31913E-06 | 0 | -5.21567E-11 |
| 23 | 0 | 4.54848E-05 | -2.78523E-08 | 1.95054E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.22 | mm | 0.0489 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.215 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 11.4148). The patent means something else, or the number was misread.
