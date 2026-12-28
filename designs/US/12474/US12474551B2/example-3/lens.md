# Camera lens, 11 elements, 29.787 mm, f/3.6

- lens: US12474551B2/example-3
- source: US12474551B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.787
- f_number: 3.6
- half_field_deg: 24.32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 6 aspheric surfaces. The focal length is 29.787 mm at f/3.6, with a half field of
24.32 degrees.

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
- Half field: 24.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.31333 | 1.3 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 10.98845 | 2.123 | air | asphere |
| 3 | 1446.75612 | 1.573 | 1.74001 / 28.29 | element 2 |
| 4 | 25.83735 | 3.123 | air |  |
| 5 | 27.58823 | 2.698 | 1.95906 / 17.47 | element 3 |
| 6 | 259.84895 | 1.737 | air |  |
| 7 | infinity | 2.125 | air | stop |
| 8 | 30.62209 | 7.253 | 1.497 / 81.54 | element 4 |
| 9 | -15.40905 | 1.03 | air |  |
| 10 | -14.65057 | 1 | 1.80809 / 22.76 | element 5 |
| 11 | 37.3171 | 3.46 | 1.497 / 81.54 | element 6 |
| 12 | -28.14856 | 0.455 | air |  |
| 13 | 46.2684 | 4.343 | 1.8061 / 40.73 | element 7, asphere |
| 14 | -17.13374 | 1.5 | air | asphere |
| 15 | 76.3938 | 1.904 | 1.95906 / 17.47 | element 8 |
| 16 | -74.86224 | 0.516 | air |  |
| 17 | -61.33297 | 0.85 | 1.8061 / 40.73 | element 9, asphere |
| 18 | 15.39607 | 11.429 | air | asphere |
| 19 | 248.85615 | 1 | 1.95375 / 32.32 | element 10 |
| 20 | 28.88661 | 5.338 | 1.51742 / 52.19 | element 11 |
| 21 | -49.34714 | 16.521 | air |  |
| 22 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 23 | infinity | 1.087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.9751485E-04 | 0 | -1.0132173E-05 | 0 | 1.0671768E-07 | 0 | 6.5801815E-10 |
| 2 | 0 | 7.2000969E-04 | 0 | -5.3026237E-06 | 0 | -1.0814026E-07 | 0 | 4.9168577E-09 |
| 13 | 0 | -2.623115E-05 | 0 | 1.7993733E-07 | 0 | -2.1752522E-09 | 0 | -1.614085E-12 |
| 14 | 0 | 4.091145E-05 | 0 | -2.9243019E-08 | 0 | 2.8850724E-09 | 0 | -7.3435262E-11 |
| 17 | 0 | 1.0977707E-05 | -1.1315562E-07 | -8.8793017E-08 | -5.3686643E-09 | 3.9823449E-10 | -6.2137577E-10 | 1.9263992E-10 |
| 18 | 0 | 9.209684E-06 | 1.0061401E-06 | -6.5718822E-08 | -6.0523136E-09 | -7.220118E-10 | -1.3662102E-10 | -6.1433104E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.2659866E-11 | 0 | -9.1519347E-13 | 0 | 2.2157934E-14 | 0 |
| 2 | 0 | -1.0928645E-11 | 0 | 1.4171842E-12 | 0 | -8.5045392E-15 | 0 |
| 13 | 0 | -5.159325E-13 | 0 | 1.8603577E-14 | 0 | -1.3849944E-16 | 0 |
| 14 | 0 | 4.8639212E-13 | 0 | 1.6795208E-15 | 0 | -5.9865271E-18 | 0 |
| 17 | -2.896207E-11 | 1.8105401E-13 | 6.1814263E-14 | 4.0679142E-14 | -4.5581678E-15 | -3.0725995E-16 | -5.0613008E-17 |
| 18 | -5.5117273E-12 | -5.6187834E-13 | -7.9635707E-14 | 7.0219332E-15 | 1.8155451E-15 | 7.8363992E-16 | 3.5554626E-16 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 |
| 17 | 5.6534708E-17 | -3.5207258E-18 | -2.7512125E-19 |
| 18 | 3.8921617E-17 | -1.0664261E-17 | -4.0407211E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.787 | mm | 0.119 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.32 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
