# Camera lens, 8 elements, 18.3 mm, f/2.56

- lens: US8526128B2/example-3
- source: US8526128B2
- example: Example 3, in text.md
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d7 | d15 |
|---|---|---|---|
| 1 | infinity | 3.81 | 15.9 |
| 2 | 200 | 3.41 | 17.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.65 | 1.2 | 1.5163 / 64.1 | element 1, asphere |
| 2 | 9.52 | 6.7 | air | asphere |
| 3 | infinity | 1 | 1.74 / 28.3 | element 2, stop |
| 4 | 41.99 | 0.7 | air |  |
| 5 | 18.53 | 2.5 | 1.8348 / 42.7 | element 3 |
| 6 | -721.82 | 2.2 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 22.29 | 3.9 | 1.8348 / 42.7 | element 4 |
| 9 | -12.82 | 1 | 1.6034 / 38 | element 5 |
| 10 | 31.75 | 3.3 | air |  |
| 11 | -11.5 | 0.9 | 1.8081 / 22.8 | element 6 |
| 12 | 1396.54 | 2.5 | 1.8348 / 42.7 | element 7 |
| 13 | -17.07 | 0.1 | air |  |
| 14 | -120.59 | 2.2 | 1.8014 / 45.4 | element 8 |
| 15 | -25.01 | d15 | air | asphere |
| 16 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.415285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 6.848E-05 | -1.392E-06 | 1.123E-08 | -4.372E-11 | 6.571E-14 |
| 2 | -0.118 | 7.334E-05 | 5.982E-08 | -3.967E-08 | 5.909E-10 | -3.021E-12 |
| 15 | 0 | 8.333E-05 | -3.402E-07 | 1.633E-08 | -1.82E-10 | 8.154E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.3 | mm | 0.0732 | printed | lens table of Example 3 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 0.41529 | mm | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The spaces after surface 7, 15 of the patent change with the object distance. The table gives all
  printed settings.
- The half field is the least one the text names for these examples (38 degrees or more), not one
  printed next to the table.
