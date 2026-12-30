# Camera lens, 8 elements, 18.3 mm, f/2.56

- lens: US8526128B2/example-4
- source: US8526128B2
- example: Example 4, in text.md
- type: camera lens
- elements: 8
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
portable information terminal device with the image-forming lens". It has 8 elements and 3 aspheric
surfaces. The focal length is 18.3 mm at f/2.56, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d7 | d15 |
|---|---|---|---|
| 1 | infinity | 3.93 | 15.9 |
| 2 | 200 | 3.41 | 17.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.74 | 1.2 | 1.5891 / 61.2 | element 1, asphere |
| 2 | 9.52 | 6 | air | asphere |
| 3 | -23.31 | 1 | 1.738 / 32.3 | element 2 |
| 4 | -240.38 | 0.1 | air |  |
| 5 | 25.75 | 3.9 | 1.8348 / 42.7 | element 3 |
| 6 | -36.68 | 2.1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 21.88 | 4 | 1.8348 / 42.7 | element 4 |
| 9 | -12.24 | 1 | 1.5927 / 35.3 | element 5 |
| 10 | 25.79 | 3.2 | air |  |
| 11 | -12.03 | 0.9 | 1.8081 / 22.8 | element 6 |
| 12 | -226.3 | 2.3 | 1.8348 / 42.7 | element 7 |
| 13 | -16.65 | 0.1 | air |  |
| 14 | -61.77 | 2.2 | 1.8014 / 45.4 | element 8, asphere |
| 15 | -22.31 | d15 | air |  |
| 16 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.519750 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.782 | 2.119E-04 | -3.985E-06 | 3.189E-08 | -1.666E-10 | 0 | 0 | 0 |
| 2 | 0.235 | 2.716E-04 | -2.065E-06 | -3.073E-08 | 8.787E-10 | -9.428E-12 | 0 | 0 |
| 14 | 0 | -9.174E-05 | 9.423E-08 | -1.11E-08 | 1.83E-10 | -3.459E-12 | 3.667E-14 | -1.729E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.3 | mm | 0.0732 | printed | lens table of Example 4 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 0.51975 | mm | 0.05 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The spaces after surface 7, 15 of the patent change with the object distance. The table gives all
  printed settings.
- The table prints D2 = 13.9 for infinity. This is a misprint of 15.9: with 13.9 the image lies 2.52
  mm behind the cover glass, in all other examples about 0.5 mm. With 15.9 it is 0.52 mm, and the
  printed setting for 200 mm gives 0.48 mm.
- The half field is the least one the text names for these examples (38 degrees or more), not one
  printed next to the table.
