# Zoom lens, 10 elements, 18.003 to 55.989 mm, f/3.55 to 4.55

- lens: US9164259B2/example-3
- source: US9164259B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.003 to 55.989
- f_number: 3.55 to 4.55
- half_field_deg: 38.27 to 14.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zooming optical system, imaging optical device,
and digital device". It has 10 elements and 4 aspheric surfaces. The focal length is 18.003 to
55.989 mm at f/3.55 to 4.55, with a half field of 38.27 to 14.23 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.003 | 3.55 | 38.265 | 0.723 | 15.564 | 5.68 | 4.117 | 12 | 0.99803 |
| 2 | 31.754 | 4 | 24.094 | 6.78 | 5.395 | 4.463 | 5.334 | 20.502 | 0.992659 |
| 3 | 55.989 | 4.55 | 14.232 | 24.395 | 1.5 | 7.797 | 2 | 27.392 | 0.985569 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.021 | 2.2 | 1.84666 / 23.78 | element 1 |
| 2 | 35.177 | 5.817 | 1.7725 / 49.65 | element 2 |
| 3 | 322.567 | d3 | air |  |
| 4 | 37.447 | 1.2 | 1.90366 / 31.31 | element 3 |
| 5 | 13.054 | 9.095 | air |  |
| 6 | -17.897 | 0.8 | 1.48749 / 70.45 | element 4 |
| 7 | 23.009 | 2.412 | 1.84666 / 23.78 | element 5 |
| 8 | -5284.098 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 14.1 | 2.647 | 1.58313 / 59.38 | element 6, asphere |
| 11 | 166.87 | 0.806 | air | asphere |
| 12 | 66.419 | 1 | 1.72342 / 37.99 | element 7 |
| 13 | 11.739 | 10.724 | 1.497 / 81.61 | element 8 |
| 14 | -13.942 | d14 | air |  |
| 15 | -23.916 | 2.217 | 1.4971 / 81.56 | element 9, asphere |
| 16 | -17.177 | d16 | air | asphere |
| 17 | -14.128 | 1 | 1.90366 / 31.31 | element 10 |
| 18 | -33.139 | d18 | air |  |
| 19 | infinity | 3 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 2.19144E-05 | 5.65984E-07 | 4.44506E-09 |
| 11 | 0 | 1.29414E-04 | 1.03284E-06 | 4.14428E-09 |
| 15 | 0 | -1.75687E-04 | -3.31203E-08 | -1.28446E-08 |
| 16 | 0 | -1.33265E-04 | 7.419E-08 | -8.73663E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.003 | mm | 0.072 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.002 | mm | 0.009 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.265 deg, position 1 | 12.982 | mm | 0.26 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 31.754 | mm | 0.127 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.001 | mm | 0.0159 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 55.989 | mm | 0.224 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.996 | mm | 0.028 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
