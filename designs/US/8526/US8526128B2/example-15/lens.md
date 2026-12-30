# Camera lens, 10 elements, 18.3 mm, f/2.54

- lens: US8526128B2/example-15
- source: US8526128B2
- example: Example 15, in text.md
- type: camera lens
- elements: 10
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
portable information terminal device with the image-forming lens". It has 10 elements and 2 aspheric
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d10 | d18 |
|---|---|---|---|
| 1 | infinity | 4.97 | 14.95 |
| 2 | 200 | 4.86 | 16.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.81 | 1 | 1.4875 / 70.2 | element 1 |
| 2 | 8.59 | 3.2 | air | asphere |
| 3 | 25.44 | 1.5 | 1.6259 / 35.7 | element 2 |
| 4 | 36.81 | 0.1 | air |  |
| 5 | 21.62 | 1.5 | 1.5174 / 52.4 | element 3 |
| 6 | 59.19 | 1.4 | air |  |
| 7 | -20.2 | 0.9 | 1.6398 / 34.5 | element 4 |
| 8 | 16.33 | 2.6 | 1.883 / 40.8 | element 5 |
| 9 | -30.6 | 2.2 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 23 | 4 | 1.883 / 40.8 | element 6 |
| 12 | -15.98 | 0.8 | 1.6129 / 37 | element 7 |
| 13 | 32.12 | 2.6 | air |  |
| 14 | -20.8 | 0.8 | 1.8467 / 23.8 | element 8 |
| 15 | 31.58 | 3.4 | 1.8348 / 42.7 | element 9 |
| 16 | -28 | 0.1 | air |  |
| 17 | -75.33 | 2 | 1.854 / 40.4 | element 10 |
| 18 | -26.27 | d18 | air | asphere |
| 19 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.510334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.2533 | -2.254E-05 | 4.226E-07 | -1.066E-08 | 6.961E-11 |
| 18 | -24.622 | -8.962E-05 | 1.92E-06 | -1.294E-08 | 4.865E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.3 | mm | 0.0732 | printed | lens table of Example 15 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 0.51033 | mm | 0.17 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The spaces after surface 10, 18 of the patent change with the object distance. The table gives all
  printed settings.
- At the near setting the image lies 0.13 mm from the focus for infinity. The spaces fit an object
  at 217 mm better than at the printed 200 mm.
- The half field is the least one the text names for these examples (38 degrees or more), not one
  printed next to the table.
