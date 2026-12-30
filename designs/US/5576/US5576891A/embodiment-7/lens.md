# Zoom lens, 7 elements, 39.233 to 101.854 mm, f/4.6 to 9.2

- lens: US5576891A/embodiment-7
- source: US5576891A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.233 to 101.854
- f_number: 4.6 to 9.2
- half_field_deg: 28.3 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
one aspheric surface. The focal length is 39.233 to 101.854 mm at f/4.6 to 9.2, with a half field of
28.3 to 12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.233 | 4.6 | 28.3 | 16.79 | 6.881994 |
| 2 | 63.225 | not given | not given | 7.97 | 32.208245 |
| 3 | 101.854 | 9.2 | 12 | 2.5 | 72.985743 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.679 | 2.02 | 1.54814 / 42.82 | element 1 |
| 2 | 28.694 | 1.58 | air |  |
| 3 | -15.302 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 76.84 | 0.14 | air |  |
| 5 | 93.549 | 4.43 | 1.51823 / 58.96 | element 3 |
| 6 | -15.572 | 0.1 | air |  |
| 7 | 32.101 | 3.64 | 1.48749 / 70.44 | element 4 |
| 8 | -20.689 | 0.5 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -34.41 | 2.95 | 1.67003 / 47.2 | element 5 |
| 11 | -17.687 | 3.02 | air |  |
| 12 | -15.921 | 1.5 | 1.6968 / 55.46 | element 6 |
| 13 | -129.918 | 3.46 | air |  |
| 14 | -17.492 | 1.8 | 1.48749 / 70.44 | element 7 |
| 15 | -36.622 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.58925 | -7.27682E-06 | -4.56851E-08 | -2.43385E-09 | -1.69026E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.233 | mm | 0.157 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 63.225 | mm | 0.253 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 101.854 | mm | 0.407 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the printed aspheric terms of surface 8 the picture is not sharp. With the signs of both A4
  and A8 changed it is, at all three positions. Two signs are not proven by this alone, so the
  printed values stay.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
