# Camera lens, 8 elements, 23.7 mm, f/2.06

- lens: US8587880B2/example-2
- source: US8587880B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.7
- f_number: 2.06
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Small-size wide angle lens and camera
including the lens". It has 8 elements and 2 aspheric surfaces. The focal length is 23.7 mm at
f/2.06, with a half field of 30.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.343 | 0.91 | 1.72825 / 28.5 | element 1 |
| 2 | 9.197 | 3.26 | 1.883 / 40.8 | element 2 |
| 3 | 69.15 | 0.9 | air |  |
| 4 | infinity | 4.53 | air | stop |
| 5 | -17.718 | 2.17 | 1.883 / 40.8 | element 3 |
| 6 | -13.534 | 0.53 | air |  |
| 7 | -10.422 | 0.91 | 1.5927 / 35.3 | element 4 |
| 8 | 12.968 | 7.26 | 1.883 / 40.8 | element 5 |
| 9 | -17.423 | 0.2 | air |  |
| 10 | 209.56 | 2.5 | 1.69098 / 52.9 | element 6, asphere |
| 11 | 222.28 | 4.6 | air | asphere |
| 12 | -12.378 | 1.1 | 1.80809 / 22.8 | element 7 |
| 13 | -41.486 | 0.2 | air |  |
| 14 | 46.912 | 3.06 | 1.883 / 40.8 | element 8 |
| 15 | infinity | 2.8 | air |  |
| 16 | infinity | 2.33 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.075992 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -1 | 1.5387555E-03 | -1.0083693E-03 | 2.5302484E-04 | -3.7318858E-05 | 1.2445779E-06 | 1.7628586E-07 | -2.256765E-09 |
| 11 | -1 | 2.0469475E-03 | -1.1954551E-03 | 2.8785088E-04 | -3.6269736E-05 | 1.0269057E-06 | 7.6926863E-08 | 4.4207274E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | -1.3165662E-09 | -7.4020544E-11 | 2.2800065E-12 | 6.8038651E-13 | 5.4081154E-14 | -2.6496639E-16 | -3.0600663E-16 |
| 11 | 2.5592898E-11 | -4.7317498E-11 | -6.663465E-12 | -3.9103897E-13 | 1.0351808E-14 | 5.0304164E-15 | 3.282499E-16 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 10 | 3.3201824E-17 | 5.6387536E-18 | -1.7292708E-19 | -1.0548607E-19 |
| 11 | 6.0133134E-17 | 2.1900407E-18 | -2.6472656E-19 | -6.9192484E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.7 | mm | 0.0948 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from surface 15, plane plates counted as thickness / index |  | 5.41 | mm | 0.0216 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.9 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants, surface of the back focus.
- BF is measured from surface 15, the flat rear face of the last lens element. The printed K = 0 of
  the aspheric formula corresponds to a conic constant of -1.
