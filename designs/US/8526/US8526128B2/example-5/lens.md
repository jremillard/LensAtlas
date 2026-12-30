# Camera lens, 9 elements, 18.3 mm, f/2.53

- lens: US8526128B2/example-5
- source: US8526128B2
- example: Example 5, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.3
- f_number: 2.53
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image-forming lens, and camera device and
portable information terminal device with the image-forming lens". It has 9 elements and one
aspheric surface. The focal length is 18.3 mm at f/2.53, with a half field of 38 degrees. The table
gives it focused at infinity and at one near distance, to a magnification of -0.091.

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

| position | object distance | d8 | d17 |
|---|---|---|---|
| 1 | infinity | 3.44 | 12.38 |
| 2 | 200 | 3.14 | 14.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.77 | 0.9 | 1.618 / 63.3 | element 1 |
| 2 | 8.6 | 5.6 | air |  |
| 3 | -20.41 | 0.8 | 1.497 / 81.5 | element 2 |
| 4 | -150.02 | 0.1 | air |  |
| 5 | 17.79 | 2.9 | 1.883 / 40.8 | element 3 |
| 6 | -19.19 | 0.8 | 1.9229 / 20.9 | element 4 |
| 7 | -58.99 | 2.1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 21.71 | 3 | 1.883 / 40.8 | element 5 |
| 10 | -13.58 | 0.8 | 1.5814 / 40.9 | element 6 |
| 11 | 19.03 | 4.1 | air |  |
| 12 | -8.05 | 0.8 | 1.9229 / 20.9 | element 7 |
| 13 | -22.78 | 0.1 | air |  |
| 14 | 247.87 | 4 | 1.816 / 46.6 | element 8 |
| 15 | -13.61 | 0.1 | air |  |
| 16 | -43.62 | 1.9 | 1.8513 / 40.1 | element 9, asphere |
| 17 | -29.2 | d17 | air |  |
| 18 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.48729 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | -9.824E-05 | -2.028E-07 | -1.981E-09 | 2.483E-12 | -1.441E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.3 | mm | 0.0732 | printed | lens table of Example 5 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 0.48729 | mm | 0.05 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The spaces after surface 8, 17 of the patent change with the object distance. The table gives all
  printed settings.
- The half field is the least one the text names for these examples (38 degrees or more), not one
  printed next to the table.
