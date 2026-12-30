# Zoom lens, 11 elements, 36 to 77.4 mm, f/3.5 to 6.5

- lens: US5270857A/example-2
- source: US5270857A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 77.4
- f_number: 3.5 to 6.5
- half_field_deg: 31.7 to 15.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system for stabilizing an image". It
has 11 elements and 2 aspheric surfaces. The focal length is 36 to 77.4 mm at f/3.5 to 6.5, with a
half field of 31.7 to 15.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d23 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 31.7 | 22.81 | 5.66 | 22.07058 |
| 2 | 59.5 | not given | not given | 8.51 | 2.26 | 41.753606 |
| 3 | 77.4 | 6.5 | 15.15 | 0.81 | 3.19 | 49.563274 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.86 | 2 | 1.6968 / 55.5 | element 1 |
| 2 | 29.93 | 3.84 | air |  |
| 3 | 246.17 | 1.8 | 1.59204 / 50.5 | element 2 |
| 4 | 23.34 | 2.27 | air |  |
| 5 | 20.07 | 3.3 | 1.76272 / 29.9 | element 3, asphere |
| 6 | 36.86 | d6 | air |  |
| 7 | 23.19 | 2.3 | 1.6968 / 55.5 | element 4 |
| 8 | 182.54 | 0.15 | air |  |
| 9 | 22.5 | 2.2 | 1.73633 / 49.6 | element 5 |
| 10 | 68.62 | 0.15 | air |  |
| 11 | 25.21 | 2 | 1.77347 / 49.6 | element 6 |
| 12 | 72.32 | 0.88 | air |  |
| 13 | -60.51 | 2.4 | 1.81292 / 24.4 | element 7 |
| 14 | 14.39 | 1.82 | air |  |
| 15 | 791.02 | 2.5 | 1.68691 / 35.7 | element 8 |
| 16 | -21.56 | 1.2 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -70.71 | 3 | 1.5609 / 35.9 | element 9 |
| 19 | -14.67 | 1.5 | air | asphere |
| 20 | -11.68 | 0.8 | 1.883 / 40.8 | element 10 |
| 21 | 104.31 | 0.06 | air |  |
| 22 | 111.65 | 3 | 1.58347 / 30.2 | element 11 |
| 23 | -24.38 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -9.349E-06 | -6.576E-09 | -6.939E-11 |
| 19 | 0 | -4.621E-05 | 3.168E-07 | -8.952E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 59.5 | mm | 0.238 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 77.4 | mm | 0.31 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 2 omega = 30.3 to 63.4 degrees beside f = 36 to 77.4. The larger angle belongs
  to the short focal length: 36 mm and 31.7 degrees give an image height of 22 mm, 77.4 mm and 15.15
  degrees give 21 mm.
- The patent gives the first asphere as "R3". With it there the spots on the axis are 17, 103 and
  142 micrometers at the three focal lengths. On surface 5 they are 10, 3 and 1 micrometers, so
  surface 5 is taken.
