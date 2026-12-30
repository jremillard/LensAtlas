# Camera lens, 11 elements, 12.187 mm, f/2.05

- lens: US8248716B2/example-1
- source: US8248716B2
- example: Example 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 12.187
- f_number: 2.05
- half_field_deg: 45.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporating the same". It has 11 elements and 4 aspheric surfaces. The focal length is
12.187 mm at f/2.05, with a half field of 45.6 degrees. The table gives it focused at infinity and
at one near distance, to a magnification of -0.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d19 | d21 |
|---|---|---|---|
| 1 | infinity | 3.0348 | 15.043251 |
| 2 | 139.23 | 1.4977 | 16.681551 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.689 | 1.75 | 1.7859 / 44.2 | element 1 |
| 2 | 14.086 | 2.476 | air |  |
| 3 | 17.166 | 1.7 | 1.6779 / 55.34 | element 2, asphere |
| 4 | 9.445 | 4.947 | air | asphere |
| 5 | 92.675 | 2.74 | 1.883 / 40.8 | element 3 |
| 6 | -40.381 | 0.635 | air |  |
| 7 | -27.836 | 1.2 | 1.48749 / 70.23 | element 4 |
| 8 | 13.649 | 3.437 | 1.72151 / 29.23 | element 5 |
| 9 | 82.751 | 1.645 | air |  |
| 10 | 52.005 | 0.9 | 1.76182 / 26.52 | element 6 |
| 11 | 17.076 | 0.189 | air |  |
| 12 | 12.054 | 3.382 | 1.697 / 48.52 | element 7 |
| 13 | -43.211 | 1.134 | air |  |
| 14 | infinity | 4.73 | air | stop |
| 15 | -8.981 | 0.8 | 1.80518 / 25.42 | element 8 |
| 16 | 28.124 | 2.284 | 1.883 / 40.8 | element 9 |
| 17 | -41.231 | 0.15 | air |  |
| 18 | 56.295 | 4.921 | 1.7432 / 49.34 | element 10, asphere |
| 19 | -14.456 | d19 | air | asphere |
| 20 | 25.519 | 3.571 | 1.51742 / 52.43 | element 11 |
| 21 | -1000 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.5882 | -3.2612E-05 | 1.3916E-07 | -1.3823E-09 | 6.9311E-12 | 0 |
| 4 | -0.2345 | -1.0137E-04 | -1.7688E-07 | -1.1612E-08 | 1.2299E-10 | -8.6949E-13 |
| 18 | -38.907 | 7.1773E-05 | 1.7227E-06 | -1.3823E-09 | 6.9311E-12 | 0 |
| 19 | -2.6656 | 6.5273E-07 | 1.7649E-06 | 2.562E-09 | 1.6732E-10 | 6.6546E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.187 | mm | 0.0487 | printed | lens table of Example 1 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 16.6816 | mm | 0.08 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 19 of the patent changes with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 200 mm. The object distance
  from surface 1 follows from it.
- At the near setting the sum of the two printed spaces grows by 0.10 mm, in the other examples by
  nothing. One of them may be misprinted.
- A8 and A10 of surface 18 are printed with the same numbers as those of surface 3. One of the two
  may be a misprint; both stay as printed.
