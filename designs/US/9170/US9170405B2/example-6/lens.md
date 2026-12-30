# Camera lens, 5 elements, 28.114 mm, f/3.51

- lens: US9170405B2/example-6
- source: US9170405B2
- example: Example 6, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.114
- f_number: 3.51
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 5
elements and 2 aspheric surfaces. The focal length is 28.114 mm at f/3.51.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.1613 | 0.76 | 1.761821 / 26.52 | element 1 |
| 2 | 10 | 2.1 | 1.882997 / 40.76 | element 2 |
| 3 | 95.6598 | 1.7 | air |  |
| 4 | infinity | 4 | air | stop |
| 5 | -7.7107 | 3.3 | 1.6779 / 54.89 | element 3, asphere |
| 6 | -6.8653 | 5.81 | air | asphere |
| 7 | -6.9822 | 0.85 | 1.805181 / 25.42 | element 4 |
| 8 | -14.166 | 1.4 | air |  |
| 9 | 42.864 | 3.7 | 1.882997 / 40.76 | element 5 |
| 10 | -93.2048 | 1.7 | air |  |
| 11 | infinity | 2.8 | 1.55 / 55 |  |
| 12 | infinity | 7.279914 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 1.73094199E-04 | -4.5872439E-04 | -4.50803947E-04 | 6.31577806E-04 | -3.89467668E-04 | 1.12510035E-04 | -1.45680455E-05 |
| 6 | 0 | -5.51646389E-07 | 4.79779713E-04 | -7.50858345E-04 | 3.61911192E-04 | -7.03863703E-05 | -2.43222343E-06 | 2.66390237E-06 |

| surface | A10 |
|---|---|
| 5 | 4.57454529E-07 |
| 6 | -2.72023725E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.114 | mm | 0.112 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
