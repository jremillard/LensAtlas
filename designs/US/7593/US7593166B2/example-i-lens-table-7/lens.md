# Zoom lens, 7 elements, 4.75 mm, f/2.9

- lens: US7593166B2/example-i-lens-table-7
- source: US7593166B2
- example: Example I lens table 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 2.9
- half_field_deg: 38.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.75 mm at f/2.9, with a half field
of 38.19 degrees.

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
- Half field: 38.1926 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.24312 | 1 | 2.0114 / 39.5 | element 1 |
| 2 | 5.30798 | 2.35 | air | asphere |
| 3 | 10.04205 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 15.15011 | 13.0728 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.29075 | 2.1 | 1.80359 / 40.8 | element 3, asphere |
| 7 | 11.14632 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.80613 | 0.4769 | air |  |
| 9 | 17.37936 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 10 | -6.27006 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | -14.15969 | 2.7689 | air |  |
| 12 | 34.991 | 1.52 | 1.66547 / 55.2 | element 7, asphere |
| 13 | -20.70967 | 4.8633 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.900613 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.817516 | 3.98608E-04 | -9.60784E-07 | 7.46777E-07 | -5.70138E-08 | 1.99697E-09 | -2.50606E-11 |
| 3 | 0 | 1.068E-04 | 3.36919E-08 | -2.50692E-07 | 2.0128E-08 | -6.80328E-10 | 9.19921E-12 |
| 6 | -0.204713 | -2.84482E-04 | -1.66013E-05 | 3.34171E-06 | -3.68981E-07 | 0 | 0 |
| 12 | 0 | -2.60772E-04 | -2.07614E-05 | -1.25482E-06 | 0 | 0 | 0 |
| 13 | 0 | -4.09335E-05 | -2.78087E-05 | -1.25441E-06 | 2.34071E-08 | -1.36035E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | lens table of Example I lens table 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.90065 | mm | 0.006 | printed | lens table of Example I lens table 7 in text.md |
| ih | image height of the chief ray, magnitude | 38.1926 deg | 3.6 | mm | 0.072 | printed | lens table of Example I lens table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 1, 4, 11, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
