# Zoom lens, 6 elements, 39.3 to 102.1 mm, f/3.62 to 7.35

- lens: US5528429A/embodiment-8
- source: US5528429A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 102.1
- f_number: 3.62 to 7.35
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camara Kabushiki Kaisha from the patent "High-magnification zoom lens
system". It has 6 elements and 6 aspheric surfaces. The focal length is 39.3 to 102.1 mm at f/3.62
to 7.35. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 3.62 | not given | 1.5 | 13.751 | 7.651603 |
| 2 | 55 | 4.6 | not given | 6.537 | 8.714 | 18.560649 |
| 3 | 102.1 | 7.35 | not given | 13.177 | 2.074 | 50.544065 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32 | 1.5 | 1.80741 / 31.59 | element 1, asphere |
| 2 | -41.366 | 0.5 | air |  |
| 3 | 22.628 | 2 | 1.51728 / 69.43 | element 2, asphere |
| 4 | 126.263 | d4 | air |  |
| 5 | 19.795 | 2.5 | 1.84506 / 23.66 | element 3, asphere |
| 6 | 14.388 | 4.799 | air | asphere |
| 7 | -503.89 | 4.9 | 1.52307 / 58.57 | element 4 |
| 8 | -13.707 | 2.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -20.339 | 2.758 | 1.5834 / 30.23 | element 5, asphere |
| 11 | -21.454 | 1.791 | air | asphere |
| 12 | -15.248 | 1 | 1.618 / 63.39 | element 6 |
| 13 | -797.932 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 7.1231E-08 | 0 | 5.2195E-08 | 0 | -2.5359E-10 | 0 |
| 3 | 0 | 0 | 3.5042E-06 | 0 | 2.3103E-08 | 0 | -6.778E-10 | 0 |
| 5 | 0 | 0 | -1.2239E-04 | 0 | -9.0107E-07 | 0 | 1.1554E-09 | 0 |
| 6 | 0 | 0 | -1.0076E-04 | 0 | -1.4758E-06 | 0 | 2.4553E-08 | 0 |
| 10 | 0 | -4.2559E-04 | 2.4016E-04 | -4.1374E-05 | 4.4519E-06 | 7.3797E-08 | -4.4807E-08 | -4.2511E-10 |
| 11 | 0 | -4.0645E-04 | 1.3873E-04 | -1.2074E-05 | -2.4438E-07 | 3.9639E-08 | 4.041E-08 | -6.6676E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -3.9813E-13 | 0 | 1.7476E-15 | 0 | 0 | 0 | 0 |
| 3 | -1.555E-12 | 0 | 7.4233E-14 | 0 | 0 | 0 | 0 |
| 5 | 6.44E-11 | 0 | -1.5674E-12 | 0 | 0 | 0 | 0 |
| 6 | -2.0994E-10 | 0 | -1.6222E-12 | 0 | 6.5829E-16 | 5.8947E-17 | 0 |
| 10 | 3.4232E-10 | 7.9128E-12 | -1.9916E-12 | 6.0303E-16 | 6.4064E-16 | 1.0109E-16 | 1.1619E-17 |
| 11 | 1.1883E-10 | 3.0611E-11 | -1.3772E-12 | -1.5678E-15 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 102.1 | mm | 0.408 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
