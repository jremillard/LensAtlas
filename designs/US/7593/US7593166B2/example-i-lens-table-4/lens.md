# Zoom lens, 7 elements, 4.75 mm, f/2.89

- lens: US7593166B2/example-i-lens-table-4
- source: US7593166B2
- example: Example I lens table 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 2.89
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.75 mm at f/2.89, with a half field
of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2028 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.42437 | 1 | 1.90366 / 31.3 | element 1 |
| 2 | 4.89776 | 1.1847 | air | asphere |
| 3 | 8.0891 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 16.88754 | 13.7768 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.65929 | 2.1 | 1.883 / 40.8 | element 3, asphere |
| 7 | -24.62172 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.94896 | 0.4769 | air |  |
| 9 | 19.29167 | 0.4 | 1.847 / 23.8 | element 5 |
| 10 | 14.65353 | 1.1441 | 1.66651 / 57.1 | element 6 |
| 11 | -14.06101 | 2.7747 | air |  |
| 12 | 18.75724 | 1.52 | 1.68863 / 52.8 | element 7, asphere |
| 13 | -27.55419 | 4.2182 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.891844 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.65953 | 2.30407E-03 | -7.27546E-05 | 2.5741E-06 | -7.70188E-08 | 1.82432E-09 | -1.19096E-11 |
| 3 | 0 | 1.087E-04 | -1.27248E-05 | 3.93223E-07 | -6.10505E-09 | -7.18248E-11 | 9.95377E-12 |
| 6 | -0.225155 | -2.98075E-04 | 5.33405E-06 | -1.23773E-06 | 2.34913E-08 | 0 | 0 |
| 12 | 0 | 1.79016E-04 | -1.52889E-05 | 6.51122E-07 | 0 | 0 | 0 |
| 13 | 0 | 5.32531E-04 | -4.17758E-05 | 2.66353E-06 | -9.39823E-08 | 1.8634E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | lens table of Example I lens table 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.89182 | mm | 0.006 | printed | lens table of Example I lens table 4 in text.md |
| ih | image height of the chief ray, magnitude | 38.2028 deg | 3.6 | mm | 0.072 | printed | lens table of Example I lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 1, 4, 11, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
