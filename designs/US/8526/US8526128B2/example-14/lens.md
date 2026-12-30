# Camera lens, 10 elements, 18.3 mm, f/2.56

- lens: US8526128B2/example-14
- source: US8526128B2
- example: Example 14, in text.md
- type: camera lens
- elements: 10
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
portable information terminal device with the image-forming lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 18.3 mm at f/2.56, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d10 | d18 |
|---|---|---|---|
| 1 | infinity | 5.03 | 14.5 |
| 2 | 200 | 4.92 | 16.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.74 | 1 | 1.4875 / 70.2 | element 1 |
| 2 | 8.45 | 3.1 | air | asphere |
| 3 | 20.93 | 1.2 | 1.8503 / 32.3 | element 2 |
| 4 | 39.97 | 2 | air |  |
| 5 | -25.35 | 1.3 | 1.497 / 81.5 | element 3 |
| 6 | -18.5 | 0.1 | air |  |
| 7 | -18.19 | 0.9 | 1.6398 / 34.5 | element 4 |
| 8 | 14.61 | 2.6 | 1.883 / 40.8 | element 5 |
| 9 | -38.52 | 2.2 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 22.62 | 4 | 1.883 / 40.8 | element 6 |
| 12 | -16.98 | 0.8 | 1.6129 / 37 | element 7 |
| 13 | 31.37 | 2.6 | air |  |
| 14 | -22.16 | 0.8 | 1.8467 / 23.8 | element 8 |
| 15 | 32.82 | 3.4 | 1.8348 / 42.7 | element 9 |
| 16 | -28.49 | 0.1 | air |  |
| 17 | -91.68 | 2 | 1.854 / 40.4 | element 10 |
| 18 | -27.85 | d18 | air | asphere |
| 19 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.498230 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1284 | 2.211E-05 | -9.313E-07 | 1.637E-08 | -2.689E-10 |
| 18 | -27.846 | -6.811E-05 | 1.598E-06 | -1.011E-08 | 3.747E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.3 | mm | 0.0732 | printed | lens table of Example 14 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 0.49823 | mm | 0.05 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The spaces after surface 10, 18 of the patent change with the object distance. The table gives all
  printed settings.
- The table prints D2 = 15.18 for 200 mm. This is a misprint of 16.18: with 15.18 the image lies 1.0
  mm away from the one for infinity, with 16.18 it comes to the same place, as in the other
  examples.
- The half field is the least one the text names for these examples (38 degrees or more), not one
  printed next to the table.
- Real rays focus only within 0.09 mm. With A4 of surface 2 negative, as in example 15, it would be
  0.02 mm. The number is left as printed.
