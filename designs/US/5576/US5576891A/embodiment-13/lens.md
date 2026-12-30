# Zoom lens, 7 elements, 39.133 to 101.742 mm, f/4.6 to 9.2

- lens: US5576891A/embodiment-13
- source: US5576891A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.133 to 101.742
- f_number: 4.6 to 9.2
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
one aspheric surface. The focal length is 39.133 to 101.742 mm at f/4.6 to 9.2, with a half field of
28.4 to 12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.133 | 4.6 | 28.4 | 16.51 | 7.277301 |
| 2 | 63.112 | not given | not given | 7.86 | 31.997874 |
| 3 | 101.742 | 9.2 | 12 | 2.5 | 71.823822 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.895 | 2.06 | 1.60342 / 38.01 | element 1 |
| 2 | 36.725 | 2.06 | air |  |
| 3 | -15.791 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 21.788 | 5 | 1.58913 / 61.25 | element 3 |
| 5 | -16.774 | 0.36 | air |  |
| 6 | 51.723 | 3.38 | 1.58913 / 61.25 | element 4, asphere |
| 7 | -21.733 | 0.5 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -59.436 | 2.86 | 1.702 / 40.2 | element 5 |
| 10 | -21.012 | 2.61 | air |  |
| 11 | -18.787 | 1.5 | 1.7725 / 49.62 | element 6 |
| 12 | -789.791 | 3.62 | air |  |
| 13 | -17.054 | 1.8 | 1.48749 / 70.44 | element 7 |
| 14 | -41.127 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1.85517 | -5.32884E-06 | 5.51716E-08 | -6.57451E-10 | 4.62473E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.133 | mm | 0.157 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 63.112 | mm | 0.252 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 101.742 | mm | 0.407 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d8 at the middle position is printed as 7.81. With 7.86 the printed focal length 63.112
  comes out to all digits, with 7.81 it would be 63.336.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
