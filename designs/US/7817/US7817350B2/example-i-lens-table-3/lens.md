# Zoom lens, 6 elements, 4.89 to 8.94 mm, f/3.33 to 4.22

- lens: US7817350B2/example-i-lens-table-3
- source: US7817350B2
- example: Example I lens table 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.89 to 8.94
- f_number: 3.33 to 4.22
- half_field_deg: 35 to 21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 4.89 to 8.94 mm at f/3.33 to 4.22,
with a half field of 35 to 21 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.89 | 3.33 | 35 | 14.99 | 2.99 | 5.710193 |
| 2 | 8.94 | 4.22 | 21 | 6.53 | 8.79 | 5.206218 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.965 | 1 | 1.8047 / 41 | element 1 |
| 2 | 5.427 | 1.81 | air | asphere |
| 3 | 9.148 | 1.86 | 1.9972 / 20.6 | element 2 |
| 4 | 17.107 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.114 | 2.125 | 1.8047 / 41 | element 3, asphere |
| 7 | -387.635 | 0.4 | 1.78472 / 25.7 | element 4 |
| 8 | 3.5 | 0.43 | air |  |
| 9 | 11.497 | 1.4 | 1.52996 / 55.8 | element 5, asphere |
| 10 | -13.861 | d10 | air |  |
| 11 | 22.41 | 1.838 | 1.66547 / 55.2 | element 6 |
| 12 | -23.299 | d12 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.506216 | -7.77575E-05 | -3.72675E-06 | -9.35176E-07 | 4.83246E-08 | -7.27227E-10 |
| 4 | 0.19781 | -9.96361E-05 | 1.24089E-05 | -1.05549E-07 | -1.50045E-08 | 3.50971E-10 |
| 6 | -0.334609 | -5.57901E-05 | -9.92799E-05 | 6.44294E-05 | -1.50265E-05 | 1.22579E-06 |
| 9 | 0 | -8.27843E-05 | -8.14616E-06 | 0 | 0 | 0 |
| 12 | 0 | 1.95523E-04 | -5.80844E-06 | -1.06764E-06 | 1.1529E-07 | -3.18056E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.89 | mm | 0.0196 | printed | lens table of Example I lens table 3 in text.md |
| f_2 | focal length | position 2 | 8.94 | mm | 0.0358 | printed | lens table of Example I lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a third position (d4 1.79, d10 17.97, d12 2.48, f 16.82). It is left out: the
  table gives a focal length of 16.26 there, and the image distance does not fit either.
- The patent mentions two plane plates in front of the image and gives no dimensions, so the last
  thickness here is longer than the printed d12 (4.14, 3.56).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
