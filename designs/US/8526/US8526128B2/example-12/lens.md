# Camera lens, 8 elements, 18.3 mm, f/2.51

- lens: US8526128B2/example-12
- source: US8526128B2
- example: Example 12, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.3
- f_number: 2.51
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image-forming lens, and camera device and
portable information terminal device with the image-forming lens". It has 8 elements and 2 aspheric
surfaces. The focal length is 18.3 mm at f/2.51, with a half field of 38 degrees. The table gives it
focused at infinity and at one near distance, to a magnification of -0.09.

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

| position | object distance | d8 | d15 |
|---|---|---|---|
| 1 | infinity | 2.72 | 11.6 |
| 2 | 200 | 2.34 | 13.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.7 | 1 | 1.603 / 65.4 | element 1 |
| 2 | 10.37 | 4.7 | air |  |
| 3 | 32.38 | 2 | 1.883 / 40.8 | element 2 |
| 4 | 433.33 | 1.3 | air |  |
| 5 | -30.73 | 0.8 | 1.5927 / 35.3 | element 3 |
| 6 | 11.06 | 4 | 1.883 / 40.8 | element 4 |
| 7 | -50.78 | 2.1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 21.19 | 4 | 1.883 / 40.8 | element 5 |
| 10 | -13.84 | 0.8 | 1.7174 / 29.5 | element 6 |
| 11 | 18.12 | 4 | air |  |
| 12 | -9.92 | 0.8 | 1.9068 / 21.2 | element 7, asphere |
| 13 | -17.66 | 0.1 | air | asphere |
| 14 | -1601.33 | 5.5 | 1.883 / 40.8 | element 8 |
| 15 | -15 | d15 | air |  |
| 16 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.439797 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | 1.702E-05 | 8.936E-07 | 0 | 0 | 0 |
| 13 | -2.424 | 1.035E-04 | 1.196E-06 | 1.421E-09 | -1.023E-10 | 3.055E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.3 | mm | 0.0732 | printed | lens table of Example 12 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 0.4398 | mm | 0.05 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The spaces after surface 8, 15 of the patent change with the object distance. The table gives all
  printed settings.
- The half field is the least one the text names for these examples (38 degrees or more), not one
  printed next to the table.
