# Wide-angle lens, 6 elements, 6.26 mm, f/1.6

- lens: US10082648B2/table-21
- source: US10082648B2
- example: Table 21, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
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
and 4 aspheric surfaces. The focal length is 6.26 mm at f/1.6, with a half field of 50 degrees.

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
| 1 | 5.661 | 3.869 | 1.58313 / 59.5 | element 1, asphere |
| 2 | 2.445 | 3.918 | air | asphere |
| 3 | -8.553 | 2.5 | 1.88202 / 37.2 | element 2, asphere |
| 4 | -7.324 | 0.34 | air | asphere |
| 5 | infinity | 3.569 | air | stop |
| 6 | 25.08 | 4.1 | 1.55032 / 75.5 | element 3 |
| 7 | -10.986 | 0.138 | air |  |
| 8 | 15.231 | 1 | 1.92286 / 20.9 | element 4 |
| 9 | 6.525 | 3.734 | 1.7725 / 49.6 | element 5 |
| 10 | 28.103 | 0.1 | air |  |
| 11 | 8.654 | 3.665 | 1.55032 / 75.5 | element 6 |
| 12 | 123.416 | 1 | air |  |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 2.434 | air |  |
| 15 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 0 | -3.47741E-04 | -1.38749E-05 | -1.44077E-06 | 7.07668E-08 | -1.15489E-09 | 6.76641E-12 |
| 2 | -1 | 0 | 2.34139E-04 | -1.57714E-04 | -1.79401E-05 | 2.77809E-06 | -1.31636E-07 | 2.61888E-09 |
| 3 | -1 | 9.86161E-05 | -8.50683E-04 | -1.57785E-04 | 2.1792E-05 | -2.65296E-06 | 1.86141E-07 | -5.8514E-09 |
| 4 | -1 | 2.60017E-04 | -6.84008E-04 | -8.48713E-06 | -2.46909E-08 | -8.37064E-08 | 1.25123E-08 | -5.52069E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.82 | mm | 0.0764 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
