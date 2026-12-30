# Zoom lens, 9 elements, 4.371 to 12.622 mm, f/2.32 to 4

- lens: US6614599B1/example-6
- source: US6614599B1
- example: Example 6 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.371 to 12.622
- f_number: 2.32 to 4
- half_field_deg: 38.1 to 13.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 9 elements and 3 aspheric surfaces. The focal length is 4.371 to 12.622 mm
at f/2.32 to 4, with a half field of 38.1 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 4.371 | 2.32 | 38.1 | 18.99 | 0.5 | 4.377641 |
| 2 | 4.898 | 2.42 | 34.8 | 15.85 | 1.25 | 4.319412 |
| 3 | 12.622 | 4 | 13.9 | 1 | 11.73 | 2.467048 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.445 | 1.1 | 1.6968 | element 1 |
| 2 | 11.792 | 2.81 | air |  |
| 3 | 68.2 | 1 | 1.6968 | element 2 |
| 4 | 14.028 | 3.16 | air |  |
| 5 | -23.225 | 0.9 | 1.883 | element 3 |
| 6 | -4325.882 | 1.34 | air |  |
| 7 | -20.775 | 1.72 | 1.80518 | element 4 |
| 8 | -11.656 | d8 | air |  |
| 9 | infinity | 1.7 | air | stop |
| 10 | 6.001 | 2.03 | 1.60311 | element 5, asphere |
| 11 | -18.104 | 2.19 | air |  |
| 12 | 132.728 | 1.01 | 1.61272 | element 6, asphere |
| 13 | -11.24 | 0.5 | 1.74077 | element 7 |
| 14 | 4.411 | 1.28 | air |  |
| 15 | 7.374 | 1.11 | 1.60342 | element 8 |
| 16 | 53.534 | d16 | air |  |
| 17 | 88.907 | 4.56 | 1.56384 | element 9, asphere |
| 18 | -8.781 | d18 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -6.37232E-04 | -4.39285E-06 | -1.16573E-06 | 3.24269E-08 |
| 12 | 0 | 3.49239E-04 | -1.39146E-05 | 3.75806E-06 | 5.39048E-09 |
| 17 | 0 | -1.22514E-03 | -1.0483E-05 | -6.78577E-07 | 4.26779E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.371 | mm | 0.0175 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 4.898 | mm | 0.0196 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 12.622 | mm | 0.0505 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints one space between surface 18 and the image, 4.35. It fits the first position
  within 0.03. At the other positions the calculated image is nearer, so the last lens has to move
  as well. The printed focal lengths follow at all three positions and do not depend on this space.
- Misprint corrected: the half field of the second position is printed as 24.8 degrees and taken as
  34.8. Then real rays reach the same image height as at the other two positions, 3.32 mm, the height
  that the text prints; with 24.8 degrees it is 2.23 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
