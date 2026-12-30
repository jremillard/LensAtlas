# Camera lens, 7 elements, 12.29 mm, f/2.85

- lens: US8248716B2/example-5
- source: US8248716B2
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 12.29
- f_number: 2.85
- half_field_deg: 44.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporating the same". It has 7 elements and 3 aspheric surfaces. The focal length is
12.29 mm at f/2.85, with a half field of 44.95 degrees. The table gives it focused at infinity and
at one near distance, to a magnification of -0.076.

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
- Half field: 44.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d12 | d14 |
|---|---|---|---|
| 1 | infinity | 1.5661 | 14.766736 |
| 2 | 151.62 | 0.32377 | 16.009076 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.054 | 1.3 | 1.48749 / 70.23 | element 1 |
| 2 | 10.173 | 0.669 | air |  |
| 3 | 7.579 | 1.5 | 1.51633 / 64.14 | element 2, asphere |
| 4 | 4.5 | 7.473 | air | asphere |
| 5 | 14.326 | 1.381 | 1.80518 / 25.42 | element 3 |
| 6 | 16.51 | 2.988 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 16.505 | 2.175 | 1.56384 / 60.67 | element 4 |
| 9 | -16.018 | 6.001 | air |  |
| 10 | -12.667 | 0.8 | 1.84666 / 23.78 | element 5 |
| 11 | 38.302 | 3.728 | 1.6935 / 53.21 | element 6 |
| 12 | -12.953 | d12 | air | asphere |
| 13 | 40.714 | 3.035 | 1.883 / 40.76 | element 7 |
| 14 | -96.244 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.4762 | -6.5417E-05 | -4.1244E-06 | 2.8294E-09 | 0 | 0 |
| 4 | -0.8336 | 3.4152E-04 | -4.1284E-06 | 1.1244E-07 | -6.1611E-09 | 1.0339E-10 |
| 12 | -1.0884 | 5.1215E-05 | 6.2967E-07 | 8.1825E-09 | 2.3403E-11 | -2.8727E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.29 | mm | 0.0492 | printed | lens table of Example 5 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 16.0091 | mm | 0.064 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 12 of the patent changes with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 200 mm. The object distance
  from surface 1 follows from it.
