# Camera lens, 9 elements, 24.48 mm, f/4.22

- lens: US7173768B2/table-9
- source: US7173768B2
- example: Table 9 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.48
- f_number: 4.22
- half_field_deg: 8.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Eastman Kodak Company from the patent "Zoom lens and image pickup apparatus". It
has 9 elements and 5 aspheric surfaces. The focal length is 24.48 mm at f/4.22, with a half field of
8.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.742 | 0.7 | 1.84666 / 23.78 | element 1 |
| 2 | 8.069 | 1.369 | air |  |
| 3 | infinity | 8 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 15.285 | 2 | 1.6935 / 53.18 | element 2, asphere |
| 6 | -16.088 | 10.942 | air | asphere |
| 7 | -48.338 | 0.6 | 1.835 / 42.97 | element 3 |
| 8 | 10.664 | 0.463 | air |  |
| 9 | -45.792 | 0.6 | 1.816 / 46.56 | element 4 |
| 10 | 6.021 | 1.7 | 1.84666 / 23.78 | element 5 |
| 11 | 30.291 | 0.5 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 5.903 | 1.3 | 1.68893 / 31.15 | element 6, asphere |
| 14 | 9.299 | 2.4 | air |  |
| 15 | 11.698 | 2.4 | 1.58313 / 59.44 | element 7, asphere |
| 16 | -4.781 | 0.6 | 1.80518 / 25.45 | element 8 |
| 17 | -7.44 | 2.743 | air |  |
| 18 | -37.584 | 1.2 | 1.8211 / 24.06 | element 9 |
| 19 | 15.489 | 12.231 | air | asphere |
| 20 | infinity | 2 | 1.5168 / 64.18 |  |
| 21 | infinity | 2.495 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -6.138 | 1.516E-04 | -9.451E-07 | -3.343E-09 | -3.631E-09 |
| 6 | 6.124 | 1.617E-04 | 5.028E-06 | -7.939E-08 | 1.602E-09 |
| 13 | 0.621 | -5.916E-04 | -2.124E-05 | -7.263E-07 | -2.93E-08 |
| 15 | 5.634 | -1.3E-03 | -3.833E-05 | 2.105E-06 | -1.274E-07 |
| 19 | 3.964 | -4.354E-05 | -2.284E-05 | 2.052E-06 | -8.758E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.48 | mm | 0.0979 | printed | the lens table of Table 9 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07173768-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
