# Camera lens, 9 elements, 10.711 mm, f/2.86

- lens: US8248716B2/example-4
- source: US8248716B2
- example: Example 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 10.711
- f_number: 2.86
- half_field_deg: 49.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporating the same". It has 9 elements and 4 aspheric surfaces. The focal length is
10.711 mm at f/2.86, with a half field of 49.15 degrees. The table gives it focused at infinity and
at one near distance, to a magnification of -0.067.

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
- Half field: 49.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d16 | d18 |
|---|---|---|---|
| 1 | infinity | 1.56416 | 14.534982 |
| 2 | 149.96 | 0.48612 | 15.613032 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.929 | 1.3 | 1.58913 / 61.14 | element 1 |
| 2 | 9.904 | 4.536 | air |  |
| 3 | 35.3 | 1.5 | 1.497 / 81.54 | element 2, asphere |
| 4 | 8.309 | 3.804 | air | asphere |
| 5 | 10.73 | 3.703 | 1.90366 / 31.32 | element 3 |
| 6 | 113.647 | 1.241 | air |  |
| 7 | -33.764 | 0.7 | 1.8081 / 22.76 | element 4 |
| 8 | 91.774 | 2.189 | 1.48749 / 70.23 | element 5 |
| 9 | -15.848 | 1.763 | air |  |
| 10 | infinity | 2.242 | air | stop |
| 11 | -6.274 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | -24.483 | 0.1 | air |  |
| 13 | 334.732 | 2.896 | 1.72916 / 54.68 | element 7 |
| 14 | -15.781 | 0.1 | air |  |
| 15 | -34.786 | 3.851 | 1.58913 / 61.14 | element 8, asphere |
| 16 | -9.163 | d16 | air | asphere |
| 17 | 33.907 | 3.312 | 1.72916 / 54.68 | element 9 |
| 18 | -200 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.0831E-04 | -2.8865E-06 | 1.4553E-08 | 0 | 0 |
| 4 | 0 | 5.3524E-06 | -1.0573E-06 | -1.0958E-07 | 9.0487E-10 | 0 |
| 15 | 0 | -1.5448E-04 | 2.4159E-06 | -8.1475E-09 | 0 | 0 |
| 16 | 0 | 1.0917E-04 | 4.135E-09 | 5.6916E-08 | -3.5194E-10 | 3.676E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.711 | mm | 0.0428 | printed | lens table of Example 4 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 15.613 | mm | 0.062 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 16 of the patent changes with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 200 mm. The object distance
  from surface 1 follows from it.
