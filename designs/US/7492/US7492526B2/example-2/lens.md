# Zoom lens, 11 elements, 6.455 to 73 mm, f/2.8 to 4.7

- lens: US7492526B2/example-2
- source: US7492526B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.455 to 73
- f_number: 2.8 to 4.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High zoom ratio zoom lens, optical apparatus using
the same, and method for varying focal length". It has 11 elements and 2 aspheric surfaces. The
focal length is 6.455 to 73 mm at f/2.8 to 4.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.45456 | 2.8 | not given | 1.2377 | 21.67697 | 4.18727 | 4.00252 | 2.896229 |
| 2 | 35 | not given | not given | 27.99786 | 5.70032 | 8.85304 | 7.21263 | 2.8963 |
| 3 | 73 | 4.7 | not given | 32.49665 | 0.99999 | 22.00146 | 2.29346 | 2.896406 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.7573 | 1.3 | 1.90366 / 31.31 | element 1 |
| 2 | 36.7384 | 4.3 | 1.49782 / 82.56 | element 2 |
| 3 | -190.3772 | 0.1 | air |  |
| 4 | 36.1073 | 3.4 | 1.748099 / 52.3 | element 3 |
| 5 | 306.2555 | d5 | air |  |
| 6 | -164.227 | 1 | 1.883 / 40.77 | element 4 |
| 7 | 6.5948 | 2.7 | air | asphere |
| 8 | -17.7691 | 1 | 1.816 / 46.63 | element 5 |
| 9 | 80.2761 | 0.2 | air |  |
| 10 | 18.4709 | 2 | 1.84666 / 23.82 | element 6 |
| 11 | -32.9487 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 12.7903 | 2 | 1.58313 / 59.56 | element 7, asphere |
| 14 | 287.5849 | 0.1 | air |  |
| 15 | 7.9468 | 2.4 | 1.49782 / 82.56 | element 8 |
| 16 | -94.1409 | 2.3 | air |  |
| 17 | -62.1235 | 1 | 2.00069 / 25.46 | element 9 |
| 18 | 7.2193 | 1 | air |  |
| 19 | 24.9941 | 1.5 | 1.85026 / 32.35 | element 10 |
| 20 | -22.8323 | d20 | air |  |
| 21 | 12.8103 | 1.7 | 1.49782 / 82.56 | element 11 |
| 22 | 54.7803 | d22 | air |  |
| 23 | infinity | 1.65 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 7 | -0.2676 | -9.0248E-07 | -1.6464E-08 |
| 13 | -1.3579 | -6.659E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45456 | mm | 0.0258 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 73 | mm | 0.292 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
