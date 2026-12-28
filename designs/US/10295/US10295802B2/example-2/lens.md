# Zoom lens, 13 elements, 3.92 to 53.868 mm, f/1.73 to 3.69

- lens: US10295802B2/example-2
- source: US10295802B2
- example: Example 2, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.92 to 53.868
- f_number: 1.73 to 3.69
- half_field_deg: 44 to 3.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system and image pickup apparatus
using the same". It has 13 elements and 8 aspheric surfaces. The focal length is 3.92 to 53.868 mm
at f/1.73 to 3.69, with a half field of 44 to 3.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.92 | 1.731 | 44 | 0.7 | 42.422 | 21.682 | 1.809 | 5.866585 |
| 2 | 12.513 | 2.334 | 15.45 | 19.944 | 9.597 | 15.217 | 8.274 | 5.865966 |
| 3 | 53.868 | 3.694 | 3.7 | 37.993 | 1.5 | 1.201 | 22.29 | 5.864239 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.913 | 1.6 | 1.92119 / 23.96 | element 1 |
| 2 | 35.025 | 6.931 | 1.51633 / 64.14 | element 2 |
| 3 | 275.273 | 0.25 | air |  |
| 4 | 42.405 | 4.6 | 1.91082 / 35.25 | element 3 |
| 5 | 264.575 | d5 | air |  |
| 6 | 264.575 | 0.95 | 1.788 / 47.37 | element 4 |
| 7 | 10.9 | 5.812 | air |  |
| 8 | -120.313 | 0.8 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 15.518 | 5.151 | air | asphere |
| 10 | 45.483 | 2.7 | 1.92286 / 20.88 | element 6 |
| 11 | -120.498 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 19.628 | 4.725 | 1.8061 / 40.88 | element 7, asphere |
| 14 | -850 | 5.541 | air | asphere |
| 15 | 28.431 | 0.65 | 1.85478 / 24.8 | element 8 |
| 16 | 10.174 | 5.15 | 1.497 / 81.54 | element 9 |
| 17 | -30.905 | d17 | air |  |
| 18 | -58.733 | 0.7 | 1.58313 / 59.38 | element 10, asphere |
| 19 | 11.744 | 3.3 | air | asphere |
| 20 | 13.004 | 3.8 | 1.58313 / 59.38 | element 11, asphere |
| 21 | -850 | 3.8 | air | asphere |
| 22 | 18.32 | 0.6 | 2.001 / 29.13 | element 12 |
| 23 | 8.4 | 5.727 | 1.618 / 63.4 | element 13 |
| 24 | -31.484 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 1.5897E-04 | -4.6243E-06 | 6.0294E-08 | -4.3744E-10 | 1.4215E-12 |
| 9 | 0 | 5.4622E-05 | -4.8681E-06 | 6.2006E-08 | -4.3749E-10 | 1.3677E-12 |
| 13 | 0 | -8.0152E-07 | -3.4395E-07 | 9.0517E-09 | -1.4953E-10 | 9.3464E-13 |
| 14 | 0 | 2.4705E-05 | -4.0759E-07 | 1.0962E-08 | -2.0152E-10 | 1.4434E-12 |
| 18 | 0 | 1.5541E-04 | -6.7393E-06 | 2.3846E-07 | -5.0744E-09 | 5.5675E-11 |
| 19 | 0 | 1.4156E-04 | -9.5105E-06 | 3.6964E-07 | -8.929E-09 | 1.0492E-10 |
| 20 | 0 | 2.1326E-05 | -1.5883E-06 | 2.2701E-08 | -3.9311E-10 | 1.3883E-12 |
| 21 | 0 | 8.9785E-05 | -2.224E-06 | 4.2912E-08 | -8.1741E-10 | 4.855E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.92 | mm | 0.0157 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.868 | mm | 0.0235 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.0 deg, position 1 | 3.86 | mm | 0.0772 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 12.513 | mm | 0.0501 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.868 | mm | 0.0235 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 53.868 | mm | 0.215 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.868 | mm | 0.0269 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 3.56662): IH=3.86 is the printed image height; the real
  chief ray at 44° gives 3.57 (the patent's own Rimg, condition (30)) because of distortion.
