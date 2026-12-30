# Zoom lens, 12 elements, 5.8 to 17.3 mm, f/2.89 to 4.02

- lens: US7031074B2/example-2
- source: US7031074B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 17.3
- f_number: 2.89 to 4.02
- half_field_deg: 39.93 to 14.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 12 elements and 3 aspheric surfaces. The focal length is 5.8 to 17.3 mm at f/2.89
to 4.02, with a half field of 39.93 to 14.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.89 | 39.93 | 1.2 | 14.94 | 7.68 | 2 | 1.151258 |
| 2 | 11.6 | not given | not given | 8.17 | 7.97 | 1.71 | 8.01 | 1.066282 |
| 3 | 17.3 | 4.02 | 14.65 | 15.14 | 1 | 1 | 6.61 | 3.218658 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 47.947 | 4 | 1.7725 / 49.62 | element 2 |
| 3 | 777.8 | 0.1 | air |  |
| 4 | 38 | 3.13 | 1.744 / 44.9 | element 3 |
| 5 | 157.162 | d5 | air |  |
| 6 | -107.942 | 1 | 1.7495 / 35.04 | element 4, asphere |
| 7 | 7.565 | 4.95 | air |  |
| 8 | -11.99 | 1.4 | 1.48749 / 70.44 | element 5 |
| 9 | 13.998 | 4.38 | 1.7495 / 35.04 | element 6 |
| 10 | -25.914 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 10.269 | 3.34 | 1.7495 / 35.04 | element 7, asphere |
| 13 | -85.882 | 0.1 | air |  |
| 14 | 22.337 | 0.8 | 1.69895 / 30.05 | element 8 |
| 15 | 8.1 | 5.64 | 1.5168 / 64.2 | element 9 |
| 16 | -7.056 | 0.8 | 1.7552 / 27.53 | element 10 |
| 17 | 9.105 | 0.71 | air |  |
| 18 | 22.991 | 2.35 | 1.62041 / 60.34 | element 11 |
| 19 | -22.34 | d19 | air |  |
| 20 | 17.024 | 2.53 | 1.744 / 44.9 | element 12, asphere |
| 21 | -58.471 | 3.16 | air |  |
| 22 | infinity | 3.26 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.10558E-04 | -1.0197E-06 | 7.9349E-09 | -3.49749E-11 |
| 12 | 0 | -7.70888E-05 | 2.55732E-07 | -7.9445E-10 | -6.13339E-11 |
| 20 | 0 | -1.76923E-05 | 3.83822E-07 | -8.16788E-09 | 1.40087E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.3 | mm | 0.0692 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the term A10 of surface 20 as 1.40087x10^-8. It is taken as 1.40087E-10: with it
  the picture is sharp over the whole field at the longest focal length (about 0.002 mm), with the
  printed power it is not (about 0.4 mm).
