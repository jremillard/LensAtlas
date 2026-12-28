# Zoom lens, 9 elements, 5.25 to 34.4 mm, f/2.88 to 4.75

- lens: US7872808B2/embodiment-8
- source: US7872808B2
- example: Numerical Embodiment 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.25 to 34.4
- f_number: 2.88 to 4.75
- half_field_deg: 36.4 to 6.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.25 to 34.4 mm at f/2.88 to
4.75, with a half field of 36.4 to 6.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d11 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.25 | 2.88 | 36.4 | 0.88 | 17.65 | 0.98 | 0.86 | 7.1 | 1.718477 |
| 2 | 15.5 | 3.89 | 14.02 | 7.49 | 3.57 | 1.47 | 5.64 | 10.99 | 1.717992 |
| 3 | 34.4 | 4.75 | 6.42 | 15.91 | 1.66 | 1.71 | 21.7 | 7.99 | 1.719732 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.308 | 3.6 | 1.755 / 71.5 | element 1 |
| 2 | -243.826 | 0.05 | 1.62524 / 25.2 | element 2 |
| 3 | 17050.15 | d3 | air | asphere |
| 4 | 342.642 | 0.8 | 1.8352 / 53 | element 3, asphere |
| 5 | 5.915 | 1.52 | air | asphere |
| 6 | 8.642 | 1.82 | 2.14352 / 17.8 | element 4 |
| 7 | 9.914 | d7 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 8.73 | 2.2 | 1.7859 / 44.2 | element 5, asphere |
| 10 | -120.732 | 0.91 | 1.68893 / 31.1 | element 6 |
| 11 | 8.326 | d11 | air | asphere |
| 12 | 43.351 | 1.74 | 1.6968 / 55.5 | element 7 |
| 13 | -6.37 | 0.1 | air |  |
| 14 | 935.073 | 0.5 | 1.80518 / 25.4 | element 8 |
| 15 | 10.218 | d15 | air |  |
| 16 | 15.885 | 1.99 | 1.864 / 40.6 | element 9, asphere |
| 17 | -172.233 | d17 | air |  |
| 18 | infinity | 1 | 1.51633 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -634516000000 | 4.29447E-06 | -2.53297E-08 | 2.06264E-10 | -6.71335E-13 |
| 4 | 1290.95 | -5.22927E-05 | 2.08314E-07 | 1.32657E-09 | -2.07333E-11 |
| 5 | -0.651524 | 6.91311E-05 | 6.20573E-07 | -2.35829E-08 | 4.6857E-10 |
| 9 | 0 | -6.43062E-04 | -2.09563E-05 | -4.94178E-06 | 3.40676E-07 |
| 11 | -4.75553 | 1.47296E-03 | -7.54988E-05 | 0 | 0 |
| 16 | 1.20175 | -4.41475E-05 | -3.36407E-07 | -2.792E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.25 | mm | 0.021 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 15.5 | mm | 0.062 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 34.4 | mm | 0.138 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
