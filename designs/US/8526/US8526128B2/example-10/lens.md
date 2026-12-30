# Camera lens, 8 elements, 19 mm, f/2.53

- lens: US8526128B2/example-10
- source: US8526128B2
- example: Example 10, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 19
- f_number: 2.53
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image-forming lens, and camera device and
portable information terminal device with the image-forming lens". It has 8 elements and 2 aspheric
surfaces. The focal length is 19 mm at f/2.53, with a half field of 38 degrees. The table gives it
focused at infinity and at one near distance, to a magnification of -0.095.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d7 | d15 |
|---|---|---|---|
| 1 | infinity | 4.18 | 16.3 |
| 2 | 200 | 3.66 | 18.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.04 | 0.8 | 1.6188 / 63.9 | element 1 |
| 2 | 9.52 | 6.8 | air | asphere |
| 3 | -21.04 | 1 | 1.6727 / 32.1 | element 2 |
| 4 | -64.44 | 0.1 | air |  |
| 5 | 30.67 | 2.5 | 1.816 / 46.6 | element 3 |
| 6 | -40.21 | 2.1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 22.42 | 4.1 | 1.883 / 40.8 | element 4 |
| 9 | -13.96 | 1 | 1.6259 / 35.7 | element 5 |
| 10 | 26.17 | 3.3 | air |  |
| 11 | -13.72 | 0.9 | 1.8081 / 22.8 | element 6 |
| 12 | 93.61 | 2.6 | 1.8348 / 42.7 | element 7 |
| 13 | -19.29 | 0.1 | air |  |
| 14 | -83.67 | 2 | 1.8061 / 40.9 | element 8 |
| 15 | -26.05 | d15 | air | asphere |
| 16 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.457075 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.414 | 7.104E-05 | 8.861E-07 | 2.716E-09 | -7.117E-11 | 2.029E-12 |
| 15 | 0 | 7.987E-05 | -3.354E-07 | 1.75E-08 | -2.011E-10 | 9.573E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19 | mm | 0.076 | printed | lens table of Example 10 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 0.45708 | mm | 0.05 | printed | lens table of Example 10 in text.md |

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
- K of the first asphere is printed as 0.586, which is 1 + K. The table has -0.414: with it real
  rays meet within 0.04 mm, with 0.586 only within 0.5 mm. The other examples print K.
