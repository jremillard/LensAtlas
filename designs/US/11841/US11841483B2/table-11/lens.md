# Camera lens, 6 elements, 0.848 mm, f/2

- lens: US11841483B2/table-11
- source: US11841483B2
- example: Table 11, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.848
- f_number: 2
- half_field_deg: 107.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RAYS OPTICS INC. from the patent "Optical lens including five lenses of −−+−+,
−−+++ or −−+−+, or six lenses of −−−+−+ or −−++−+ refractive powers". It has 6 elements and 9
aspheric surfaces. The focal length is 0.848 mm at f/2, with a half field of 107.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 107.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.569 | 0.63 | 1.91 / 35.3 | element 1 |
| 2 | 3.916 | 2.564 | air |  |
| 3 | -3.739 | 1.063 | 1.54 / 56 | element 2, asphere |
| 4 | 1.855 | 1.436 | air | asphere |
| 5 | 9.461 | 2.344 | 1.64 / 23.5 | element 3, asphere |
| 6 | -2.735 | 0.73 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 6.075 | 1.514 | 1.54 / 56 | element 4, asphere |
| 9 | -1.173 | 0.464 | 1.64 / 23.5 | element 5, asphere |
| 10 | 11.304 | 0.1 | air | asphere |
| 11 | 2.834 | 1.595 | 1.54 / 56 | element 6, asphere |
| 12 | -2.058 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.1 |  |
| 14 | infinity | 1.205 | air |  |
| 15 | infinity | 0.4 | 1.52 / 64.1 |  |
| 16 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0.06537 | -0.01567 | 0.002719 | -0.0003299 | 2.596e-05 | -1.162e-06 | 2.26e-08 |
| 4 | 0 | 0.07252 | 0.0377 | -0.02743 | 0.01128 | -0.006205 | 0.001781 | -0.0001916 |
| 5 | 0 | 0.001813 | 0.01419 | -0.0142 | 0.007335 | -0.002148 | 0.0002421 |  |
| 6 | 0 | 0.03035 | -0.01002 | 0.002241 | -0.0002291 |  |  |  |
| 8 | 0 | 0.06968 | -0.02332 | 0.03728 | -0.04086 | 0.01888 |  |  |
| 9 | 0 | -0.3639 | 0.07845 | 0.2108 | -0.1131 |  |  |  |
| 10 | 0 | -0.01952 | 0.02232 | -0.007608 | 0.001226 |  |  |  |
| 11 | 0 | 0.000592 | -0.003108 | 0.001035 | -0.000104 |  |  |  |
| 12 | 0 | 0.04346 | 0.0144 | -0.00335 | 0.0002809 | 5.849e-05 |  |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.848 | mm | 0.0144 | printed | table 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The focal length of this lens (10f) is in table 21. The program had taken 0.834 mm of lens 10c. The
  table gives 0.836 mm, because its indices have two decimals only.
