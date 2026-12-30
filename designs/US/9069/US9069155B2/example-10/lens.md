# Zoom lens, 13 elements, 4.71 to 96.48 mm, f/1.69 to 3.2

- lens: US9069155B2/example-10
- source: US9069155B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.71 to 96.48
- f_number: 1.69 to 3.2
- half_field_deg: 33.5 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 4.71 to 96.48 mm at f/1.69 to 3.2, with a
half field of 33.5 to 1.75 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.71 | 1.69 | 33.5 | 0.85 | 26.36 | 8.81 | 6.92 |
| 2 | 96.48 | 3.2 | 1.75 | 25.9 | 1.3 | 13.46 | 2.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.6251 | 1.4 | 1.92286 / 20.9 | element 1 |
| 2 | 29.5216 | 5.01 | 1.497 / 81.5 | element 2 |
| 3 | 89.5699 | 0.1 | air |  |
| 4 | 38.3596 | 3.5 | 1.713 / 53.9 | element 3 |
| 5 | 119.2326 | 0.1 | air |  |
| 6 | 31 | 3.4 | 1.713 / 53.9 | element 4 |
| 7 | 71.9969 | d7 | air |  |
| 8 | 65.8075 | 0.7 | 1.883 / 40.8 | element 5 |
| 9 | 5.7106 | 3.3 | air |  |
| 10 | -30.1825 | 0.71 | 1.90366 / 31.3 | element 6 |
| 11 | 13.239 | 2.8 | 1.92286 / 18.9 | element 7 |
| 12 | -30.5807 | 0.1 | air |  |
| 13 | 24.4242 | 0.9 | 1.56865 / 58.6 | element 8, asphere |
| 14 | 16 | d14 | air | asphere |
| 15 | infinity | 1.4 | air | stop |
| 16 | 10.5349 | 3.5 | 1.80348 / 40.5 | element 9, asphere |
| 17 | 131.0664 | 0.22 | air | asphere |
| 18 | 10.3165 | 0.64 | 1.94595 / 18 | element 10 |
| 19 | 7.1991 | d19 | air |  |
| 20 | 20.1979 | 3.21 | 1.62299 / 58.2 | element 11 |
| 21 | -11.487 | 0.68 | 1.84666 / 23.8 | element 12 |
| 22 | -48.3822 | 0.1 | air |  |
| 23 | 145.331 | 1.95 | 1.48749 / 70.2 | element 13 |
| 24 | -22.697 | d24 | air |  |
| 25 | infinity | 1.61 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.36 | air |  |
| 27 | infinity | 0.32 | 1.5168 / 64.2 |  |
| 28 | infinity | 1.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.1834651 | -3.4142158E-03 | 3.3718902E-04 | 3.0667916E-05 | 9.7852239E-07 | -7.9667976E-07 | -2.8032428E-07 | -1.6873438E-08 |
| 14 | 0.146845 | -3.6713606E-03 | 1.609411E-04 | 1.6468667E-05 | -1.5113898E-06 | -8.7330474E-07 | -2.3811082E-07 | -3.1285245E-08 |
| 16 | -0.469643 | 5.465781E-04 | -1.1938905E-04 | 6.7505799E-06 | 3.1933226E-06 | 3.1570612E-08 | -5.4043454E-08 | -1.2311295E-08 |
| 17 | 0.022169 | 8.4494605E-04 | -1.925089E-04 | 2.5423008E-05 | 4.21386E-06 | -2.4208687E-07 | -1.5134457E-07 | 6.7220583E-09 |

| surface | A10 |
|---|---|
| 13 | 2.0276777E-08 |
| 14 | 2.1279064E-08 |
| 16 | 2.3165814E-09 |
| 17 | 1.7744574E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.71 | mm | 0.0188 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 96.48 | mm | 0.386 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
