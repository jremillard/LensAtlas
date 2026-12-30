# Camera lens, 9 elements, 18.3 mm, f/2.56

- lens: US8526128B2/example-11
- source: US8526128B2
- example: Example 11, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.3
- f_number: 2.56
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image-forming lens, and camera device and
portable information terminal device with the image-forming lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 18.3 mm at f/2.56, with a half field of 38 degrees. The table gives it
focused at infinity and at one near distance, to a magnification of -0.091.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d16 |
|---|---|---|---|
| 1 | infinity | 4.46 | 14.1 |
| 2 | 200 | 3.85 | 15.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.72 | 1.1 | 1.6516 / 58.6 | element 1 |
| 2 | 9.52 | 3.4 | air |  |
| 3 | 59.04 | 1.7 | 1.8061 / 40.4 | element 2, asphere |
| 4 | -90.61 | 1.1 | air |  |
| 5 | -18.02 | 0.9 | 1.6129 / 37 | element 3 |
| 6 | 13.37 | 3 | 1.8348 / 42.7 | element 4 |
| 7 | -29.58 | 2.2 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 21.55 | 4.3 | 1.8348 / 42.7 | element 5 |
| 10 | -13.34 | 0.8 | 1.575 / 41.5 | element 6 |
| 11 | 31.58 | 2.9 | air |  |
| 12 | -16.16 | 0.8 | 1.8467 / 23.8 | element 7 |
| 13 | 31.25 | 3.9 | 1.8348 / 42.7 | element 8 |
| 14 | -19.67 | 0.1 | air |  |
| 15 | -181.46 | 2 | 1.854 / 40.4 | element 9, asphere |
| 16 | -41.88 | d16 | air |  |
| 17 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.44735 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 16.511 | 1.057E-05 | -8.295E-07 | 3.194E-08 | -4.098E-10 | -1.55E-12 | 7.232E-14 | -6.999E-16 |
| 15 | 0 | -9.157E-05 | 1.096E-06 | -5.305E-08 | 1.237E-09 | -1.839E-11 | 1.517E-13 | -5.705E-16 |

| surface | A18 |
|---|---|
| 3 | -5.662E-18 |
| 15 | 3.284E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.3 | mm | 0.0732 | printed | lens table of Example 11 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 0.44735 | mm | 0.05 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The spaces after surface 8, 16 of the patent change with the object distance. The table gives all
  printed settings.
- The half field is the least one the text names for these examples (38 degrees or more), not one
  printed next to the table.
