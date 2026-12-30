# Zoom lens, 10 elements, 1 to 11.91 mm, f/1.85 to 2.45

- lens: US5739961A/example-11
- source: US5739961A
- example: Example 11, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.91
- f_number: 1.85 to 2.45
- half_field_deg: 35.8 to 3.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 11.91 mm at f/1.85 to 2.45, with a half field of 35.8 to 3.45
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 35.8 | 0.18 | 4.79 | 1.59 | 1.012695 |
| 2 | 4.71 | not given | not given | 3.49 | 1.21 | 0.73 | 2.128229 |
| 3 | 11.91 | 2.45 | 3.45 | 4.91 | 0.27 | 1.44 | 0.94845 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.501 | 0.27 | 1.84666 / 23.8 | element 1 |
| 2 | 6.372 | 0.3 | air |  |
| 3 | 10.526 | 0.96 | 1.6968 / 55.5 | element 2 |
| 4 | -22.822 | 0.05 | air |  |
| 5 | 5.032 | 1 | 1.6968 / 55.5 | element 3 |
| 6 | -1092.792 | d6 | air |  |
| 7 | 45.309 | 0.18 | 1.7859 / 44.2 | element 4 |
| 8 | 1.364 | 0.79 | air |  |
| 9 | -3.106 | 0.16 | 1.72 / 50.3 | element 5 |
| 10 | 1.444 | 0.68 | 1.84666 / 23.8 | element 6 |
| 11 | -19.691 | d11 | air |  |
| 12 | infinity | 0.34 | air | stop |
| 13 | 3.664 | 0.79 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -22.698 | d14 | air | asphere |
| 15 | 3.803 | 0.18 | 1.84666 / 23.8 | element 8 |
| 16 | 1.826 | 0.05 | air |  |
| 17 | 1.888 | 0.77 | 1.48749 / 70.2 | element 9 |
| 18 | -4.34 | 0.23 | air |  |
| 19 | 23.887 | 0.43 | 1.48749 / 70.2 | element 10 |
| 20 | -6.068 | 1.13 | air |  |
| 21 | infinity | 1.13 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.0880668 | -7.63064E-03 | -3.27887E-03 | -3.69625E-05 | -1.61667E-03 |
| 14 | -0.0000000000173245 | -1.43526E-04 | -2.85539E-03 | -1.45007E-03 | -8.47327E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 4.71 | mm | 0.0188 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 11.91 | mm | 0.0476 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 14 is printed as 22.698 and taken as -22.698. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
