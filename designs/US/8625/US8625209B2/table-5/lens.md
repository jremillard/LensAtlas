# Camera lens, 8 elements, 40 mm, f/3.29

- lens: US8625209B2/table-5
- source: US8625209B2
- example: Table 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 40
- f_number: 3.29
- half_field_deg: 20.9
- magnification: -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus including
imaging lens and method for manufacturing imaging lens". It has 8 elements and 2 aspheric surfaces.
The focal length is 40 mm at f/3.29, with a half field of 20.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 57.4936 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -273.7305 | 0.9 | 1.60738 / 56.75 | element 1 |
| 2 | 15.6446 | 3.1901 | air | asphere |
| 3 | 405.5452 | 2.6801 | 1.6779 / 55.4 | element 2 |
| 4 | -43.7339 | 6.30494 | air |  |
| 5 | 29.7252 | 2.9229 | 1.743997 / 44.78 | element 3 |
| 6 | -54.6146 | 2.9655 | air | asphere |
| 7 | -377.6456 | 0.9 | 1.548141 / 45.79 | element 4 |
| 8 | 22.4502 | 2 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | -195.5871 | 0.9 | 1.717362 / 29.52 | element 5 |
| 11 | 30.8796 | 3.8786 | 1.518601 / 69.98 | element 6 |
| 12 | -17.6789 | 3.1184 | air |  |
| 13 | 22.8508 | 3.1301 | 1.755199 / 27.51 | element 7 |
| 14 | 20.2392 | 1.8699 | air |  |
| 15 | 594.8761 | 1.5 | 1.699998 / 48.08 | element 8 |
| 16 | -540.1329 | 79.6188 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.8565 | -1.3795E-05 | -2.1714E-07 | -3.2037E-10 | -1.6696E-11 |
| 6 | 0.7046 | 8.6493E-07 | 2.1477E-11 | 2.8966E-11 | -7.7021E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | lens table of Table 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.62 | mm | 0.158 | printed | lens table of Table 5 in text.md |
| ih | image height of the chief ray, magnitude | 20.9 deg | 15 | mm | 0.3 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -1, like the distance of the image.
- The space after surface 4, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
