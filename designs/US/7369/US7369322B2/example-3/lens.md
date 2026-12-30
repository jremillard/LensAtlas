# Zoom lens, 10 elements, 5.944 to 17.832 mm, f/3.22 to 5.1

- lens: US7369322B2/example-3
- source: US7369322B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.944 to 17.832
- f_number: 3.22 to 5.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Imaging optical system and image pickup
apparatus". It has 10 elements and 6 aspheric surfaces. The focal length is 5.944 to 17.832 mm at
f/3.22 to 5.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.944 | 3.22 | not given | 6.508 | 0.666 | 6.873 | 1.986 | 2.428 | 0.501553 |
| 2 | 10.046 | 3.978 | not given | 3.786 | 3.388 | 4.151 | 1.22 | 5.916 | 0.499575 |
| 3 | 17.832 | 5.097 | not given | 0.5 | 6.674 | 0.865 | 1.685 | 8.737 | 0.481283 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 805.689 | 0.7 | 1.7725 / 49.36 | element 1 |
| 2 | 6.999 | 2.014 | air | asphere |
| 3 | infinity | 6.5 | 1.84666 / 23.78 |  |
| 4 | infinity | d4 | air |  |
| 5 | 38.155 | 1.568 | 1.497 / 81.61 | element 2 |
| 6 | -13.756 | 0.1 | air |  |
| 7 | 9.744 | 1.448 | 1.58913 / 61.24 | element 3 |
| 8 | 728.675 | d8 | air |  |
| 9 | -27.402 | 1.158 | 1.84666 / 23.78 | element 4 |
| 10 | -6.435 | 0.6 | 1.883 / 40.8 | element 5 |
| 11 | 12.867 | 0.558 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 14.229 | 2.089 | 1.58913 / 61.24 | element 6, asphere |
| 14 | -11.682 | 0.3 | air |  |
| 15 | 11.736 | 2.422 | 1.497 / 81.61 | element 7 |
| 16 | -10.612 | 0.688 | 1.84666 / 23.78 | element 8 |
| 17 | -49.3 | d17 | air |  |
| 18 | 40.057 | 0.6 | 1.6028 / 28.3 | element 9, asphere |
| 19 | 5.413 | d19 | air | asphere |
| 20 | 382.466 | 2.377 | 1.6028 / 28.3 | element 10, asphere |
| 21 | -9.732 | 4.818 | air | asphere |
| 22 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.65539E-04 | -3.71485E-06 | -7.13538E-08 | -5.84592E-10 |
| 13 | 0 | -2.08802E-04 | -5.01986E-06 | 6.01192E-07 | -1.88329E-08 |
| 18 | 0 | 7.8252E-04 | -1.03934E-04 | 3.86834E-06 | -1.273E-08 |
| 19 | 0 | 9.39722E-04 | -1.26571E-04 | 2.3415E-06 | 5.29475E-08 |
| 20 | 0 | -1.46721E-05 | 5.2704E-07 | -1.11171E-08 | 0 |
| 21 | 0 | 3.61472E-05 | -1.40651E-07 | 4.94206E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.944 | mm | 0.0238 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 10.046 | mm | 0.0402 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.832 | mm | 0.0713 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
