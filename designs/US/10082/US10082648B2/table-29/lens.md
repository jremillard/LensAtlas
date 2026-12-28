# Wide-angle lens, 6 elements, 6.26 mm, f/1.6

- lens: US10082648B2/table-29
- source: US10082648B2
- example: Table 29, TABLE-US-00029 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6 elements
and 6 aspheric surfaces. The focal length is 6.26 mm at f/1.6, with a half field of 50 degrees.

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
| 1 | 6.259 | 3.7 | 1.80139 / 45.5 | element 1, asphere |
| 2 | 2.71 | 2.93 | air | asphere |
| 3 | -7.403 | 2.822 | 1.85135 / 40.1 | element 2, asphere |
| 4 | -6.754 | -0.254 | air | asphere |
| 5 | infinity | 3.474 | air | stop |
| 6 | 20.346 | 3.422 | 1.55032 / 75.5 | element 3 |
| 7 | -10.46 | 0.1 | air |  |
| 8 | 10.851 | 3.357 | 1.65844 / 50.9 | element 4 |
| 9 | -10.851 | 1 | 1.84666 / 23.8 | element 5 |
| 10 | 14.583 | 1.285 | air |  |
| 11 | 7.063 | 2.861 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -83.869 | 3.658 | air | asphere |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | -3.79799E-04 | -1.13353E-05 | -8.89522E-07 | 4.73436E-08 | -7.30848E-10 | 3.84216E-12 |
| 2 | -1 | 8.03159E-05 | -2.27561E-04 | 3.04046E-05 | -3.87017E-06 | 3.30234E-07 | -8.3475E-09 |
| 3 | -1 | -1.65137E-03 | -1.8298E-04 | 2.24647E-05 | -2.69113E-06 | 8.72112E-08 | 0 |
| 4 | -1 | -8.54271E-04 | -4.96999E-05 | 6.34259E-06 | -6.66119E-07 | 2.46417E-08 | 0 |
| 11 | 0 | -2.44234E-04 | 1.78643E-06 | -9.03745E-08 | -8.31728E-10 | 0 | 0 |
| 12 | 0 | -1.55469E-04 | 2.18036E-05 | -6.95018E-07 | 7.8493E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00029 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.82 | mm | 0.0764 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
