# Zoom lens, 9 elements, 23.83 to 87.32 mm, f/5.7 to 9.6

- lens: US6043939A/table-7
- source: US6043939A
- example: Table 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.83 to 87.32
- f_number: 5.7 to 9.6
- half_field_deg: 1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 9
elements and 4 aspheric surfaces. The focal length is 23.83 to 87.32 mm at f/5.7 to 9.6, with a half
field of 1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 23.83 | 5.7 | 1 | 3.25 | 8.5 | 3.172242 |
| 2 | 87.32 | 9.6 | not given | 14.08 | 1.6 | 39.718561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.447 | 5.52 | 1.69994 / 30 | element 1 |
| 2 | 496.42 | 2.34 | air |  |
| 3 | -38.298 | 1.11 | 1.834 / 23.3 | element 2 |
| 4 | 109.725 | 0.1 | air |  |
| 5 | 11.352 | 1 | 1.5181 / 51.6 | element 3 |
| 6 | 20.873 | d6 | air |  |
| 7 | infinity | 0.18 | air | stop |
| 8 | -16.59 | 1 | 1.834 / 44.4 | element 4 |
| 9 | -26.528 | 0.38 | air |  |
| 10 | 12.049 | 4.36 | 1.48749 / 70.4 | element 5 |
| 11 | -41.066 | 0.11 | air |  |
| 12 | -201.639 | 1 | 1.834 / 27.1 | element 6 |
| 13 | 49.54 | 0.86 | air |  |
| 14 | 53.517 | 1.76 | 1.73923 / 28 | element 7, asphere |
| 15 | -22.517 | d15 | air | asphere |
| 16 | -8.204 | 1 | 1.49023 / 57.5 | element 8, asphere |
| 17 | -14.161 | 0.1 | air | asphere |
| 18 | -12.11 | 1 | 1.69742 / 56.6 | element 9 |
| 19 | -216.911 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.004197 | -8.273031E-05 | -2.718273E-07 | -4.449231E-09 | -3.09385E-11 |
| 15 | -0.2709074 | 5.020327E-05 | 3.850547E-07 | 7.653821E-09 | 6.114085E-11 |
| 16 | -1.4018526 | 3.046138E-05 | 3.287957E-08 | -4.369362E-09 | -6.376424E-11 |
| 17 | 0.2510331 | -2.863407E-05 | -1.15707E-07 | -1.121402E-09 | -8.940307E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.83 | mm | 0.0953 | printed | lens table of Table 7 in text.md |
| f_2 | focal length | position 2 | 87.32 | mm | 0.349 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the index of surface 10 is printed as 1.43749 and taken as 1.48749. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
