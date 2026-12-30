# Zoom lens, 6 elements, 10 to 40 mm, f/2.8

- lens: US4995707A/embodiment-8
- source: US4995707A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 40
- f_number: 2.8
- half_field_deg: 22.8 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 6 elements
and 3 aspheric surfaces. The focal length is 10 to 40 mm at f/2.8, with a half field of 22.8 to 6
degrees. The table gives 3 positions.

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
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.8 | 22.8 | 3.024 | 7.992 | 23.402 | 25.838882 |
| 2 | 20 | 2.8 | not given | 19.876 | 7.252 | 7.291 | 25.838801 |
| 3 | 40 | 2.8 | 6 | 30.578 | 3.302 | 0.539 | 25.838788 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.241 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 23.3432 | 2.2666 | air |  |
| 3 | 25.9015 | 9.7002 | 1.60729 / 49.19 | element 2 |
| 4 | -104.5797 | d4 | air |  |
| 5 | -20.3714 | 0.6877 | 1.863 / 41.53 | element 3 |
| 6 | 16.718 | d6 | air | asphere |
| 7 | -38.474 | 2.3071 | 1.84666 / 23.78 | element 4 |
| 8 | -17.0188 | d8 | air |  |
| 9 | infinity | 9.3104 | air | stop |
| 10 | -7.4873 | 0.7766 | 1.84666 / 23.78 | element 5 |
| 11 | -14.0521 | 0.5499 | air | asphere |
| 12 | 29.33 | 4.2147 | 1.60311 / 60.7 | element 6 |
| 13 | -8.6399 | d13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -9.4663E-05 | 2.8317E-07 | -2.8664E-10 | -9.6758E-11 |
| 11 | 0 | 0 | 0 | 8.9389E-08 | -2.3646E-09 |
| 13 | 0 | 2.3731E-04 | 1.2365E-06 | -5.5734E-10 | 5.4788E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 40 | mm | 0.16 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint: the zoom table prints the focal length of the first position as 9. The head of the
  embodiment prints 10, and this follows from the table. 10 is used.
