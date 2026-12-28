# Wide-angle lens, 6 elements, 6.32 mm, f/1.6

- lens: US10082648B2/table-9
- source: US10082648B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.32
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6 elements
and 6 aspheric surfaces. The focal length is 6.32 mm at f/1.6, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.646 | 4.13 | 1.58313 / 59.5 | element 1, asphere |
| 2 | 2.816 | 3.19 | air | asphere |
| 3 | -11.666 | 2.8 | 1.8208 / 42.7 | element 2, asphere |
| 4 | -6.72 | -0.45 | air | asphere |
| 5 | infinity | 4.69 | air | stop |
| 6 | 28.126 | 2.77 | 1.55032 / 75.5 | element 3 |
| 7 | -12.429 | 0.05 | air |  |
| 8 | 87.122 | 1 | 1.84666 / 23.8 | element 4 |
| 9 | 7.147 | 3.87 | 1.7725 / 49.6 | element 5 |
| 10 | -24.305 | 0.1 | air |  |
| 11 | 6.397 | 2.48 | 1.55332 / 71.7 | element 6, asphere |
| 12 | 8.146 | 1.5 | air | asphere |
| 13 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 14 | infinity | 1.815 | air |  |
| 15 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -7.7245E-04 | -2.8814E-05 | 9.3739E-07 | -7.6441E-09 |
| 2 | -1 | -1.6146E-03 | -1.104E-04 | 5.2617E-06 | 1.581E-07 |
| 3 | -1 | -2.0486E-03 | -1.2186E-04 | 1.1211E-06 | -5.1689E-07 |
| 4 | -1 | -1.1489E-03 | -1.7589E-05 | -3.1246E-06 | 1.6193E-07 |
| 11 | 0 | -3.5596E-04 | 2.601E-05 | -1.4268E-06 | 2.2585E-08 |
| 12 | 0 | -9.0181E-04 | 6.9375E-05 | -4.0724E-06 | 7.9856E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.32 | mm | 0.0253 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.82 | mm | 0.0764 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
