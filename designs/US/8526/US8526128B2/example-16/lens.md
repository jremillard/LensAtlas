# Camera lens, 8 elements, 18.3 mm, f/2.54

- lens: US8526128B2/example-16
- source: US8526128B2
- example: Example 16, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.3
- f_number: 2.54
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image-forming lens, and camera device and
portable information terminal device with the image-forming lens". It has 8 elements and 3 aspheric
surfaces. The focal length is 18.3 mm at f/2.54, with a half field of 38 degrees. The table gives it
focused at infinity and at one near distance, to a magnification of -0.091.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d9 | d16 |
|---|---|---|---|
| 1 | infinity | 5.44 | 14.38 |
| 2 | 200 | 4.93 | 15.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.17 | 1.1 | 1.5163 / 64.1 | element 1, asphere |
| 2 | 9.52 | 4.7 | air | asphere |
| 3 | 28.33 | 1.7 | 1.883 / 40.8 | element 2 |
| 4 | 86.37 | 1.8 | air |  |
| 5 | -18.31 | 0.9 | 1.62 / 36.3 | element 3 |
| 6 | 23 | 0.1 | air |  |
| 7 | 21.57 | 3 | 1.883 / 40.8 | element 4 |
| 8 | -33.72 | 2.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 20.85 | 4.2 | 1.883 / 40.8 | element 5 |
| 11 | -11.73 | 0.8 | 1.6727 / 32.2 | element 6 |
| 12 | 27 | 3 | air |  |
| 13 | -14.17 | 0.8 | 1.8467 / 23.9 | element 7 |
| 14 | -88 | 0.1 | air |  |
| 15 | 70.4 | 3.8 | 1.8014 / 45.4 | element 8 |
| 16 | -16.5 | d16 | air | asphere |
| 17 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.466552 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.6053 | 1.969E-04 | -3.766E-06 | 5.015E-08 | -3.432E-10 | 1.049E-12 | 0 | 0 |
| 2 | 0.1696 | 1.384E-04 | -5.402E-06 | 6.167E-08 | -6.439E-10 | 1.45E-12 | 1.468E-13 | -3.256E-15 |
| 16 | 0.3774 | 1.174E-04 | 3.79E-07 | 5.5E-09 | -8.152E-11 | 4.137E-13 | 0 | 0 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 1.874E-17 |
| 16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.3 | mm | 0.0732 | printed | lens table of Example 16 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 0.46655 | mm | 0.06 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The spaces after surface 9, 16 of the patent change with the object distance. The table gives all
  printed settings.
- The half field is the least one the text names for these examples (38 degrees or more), not one
  printed next to the table.
