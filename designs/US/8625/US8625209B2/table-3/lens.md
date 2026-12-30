# Camera lens, 9 elements, 40 mm, f/2.88

- lens: US8625209B2/table-3
- source: US8625209B2
- example: Table 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 40
- f_number: 2.88
- half_field_deg: 19.5
- magnification: -1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus including
imaging lens and method for manufacturing imaging lens". It has 9 elements and 2 aspheric surfaces.
The focal length is 40 mm at f/2.88, with a half field of 19.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 30.1597 from surface 1.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.1863 | 6 | 1.79504 / 28.69 | element 1 |
| 2 | 58.875 | 1 | air |  |
| 3 | 68.1995 | 2 | 1.743997 / 44.78 | element 2 |
| 4 | 13.4885 | 5 | air |  |
| 5 | -387.597 | 1.5 | 1.620411 / 60.29 | element 3 |
| 6 | 31.0506 | 1.18314 | air | asphere |
| 7 | 24.5747 | 3 | 1.62299 / 58.22 | element 4 |
| 8 | 471.9307 | 6.9485 | air |  |
| 9 | -112.8792 | 5 | 1.7725 / 49.61 | element 5, asphere |
| 10 | -11.0458 | 2 | 1.66446 / 35.91 | element 6 |
| 11 | 205.9194 | 16.51911 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -248.9403 | 3.5 | 1.5168 / 64.12 | element 7 |
| 14 | -27.1694 | 0.2717 | air |  |
| 15 | 61.5115 | 3.5 | 1.49782 / 82.56 | element 8 |
| 16 | -55.2687 | 3.9511 | air |  |
| 17 | 23.7808 | 1.5 | 1.75692 / 31.59 | element 9 |
| 18 | 17.8693 | 86.009 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 2.6913 | -4.44731E-05 | 1.55016E-08 | -8.34543E-10 | 4.47883E-13 |
| 9 | 70.6641 | -4.22998E-05 | 1.07281E-07 | -3.85959E-09 | 2.63986E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | lens table of Table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 46.008 | mm | 0.184 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -1, like the distance of the image.
- The space after surface 6, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
