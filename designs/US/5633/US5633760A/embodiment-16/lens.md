# Zoom lens, 7 elements, 28.388 to 54.877 mm, f/4 to 7.7

- lens: US5633760A/embodiment-16
- source: US5633760A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.388 to 54.877
- f_number: 4 to 7.7
- half_field_deg: 38.15 to 22.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.388 to 54.877 mm at f/4 to 7.7, with a half field of 38.15 to 22.45
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.3883 | 4 | 38.15 | 12.1985 | 6.461545 |
| 2 | 40.1899 | not given | not given | 6.3465 | 20.285913 |
| 3 | 54.8767 | 7.7 | 22.45 | 2.5791 | 37.48996 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.9137 | 1.507 | 1.7424 / 49.4 | element 1 |
| 2 | 17.0879 | 3.1395 | air | asphere |
| 3 | 50.088 | 3.3907 | 1.62588 / 35.7 | element 2 |
| 4 | -17.9024 | 0.9795 | air |  |
| 5 | -11.103 | 1.507 | 1.80384 / 33.9 | element 3 |
| 6 | 106.4617 | 3.3907 | 1.56384 / 60.7 | element 4 |
| 7 | -11.5964 | 0.2512 | air |  |
| 8 | 5111.9225 | 2.7628 | 1.5186 / 69.9 | element 5 |
| 9 | -15.7397 | 1.5729 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -32.5949 | 3.0139 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -24.8415 | 6.0278 | air |  |
| 13 | -10.9165 | 1.507 | 1.7481 / 52.3 | element 7 |
| 14 | -37.6591 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.99 | 5.275E-05 | 6.119E-07 | 2.883E-09 | 9.026E-11 |
| 11 | -1.9183 | 3.001E-05 | 3.118E-07 | -1.809E-09 | 2.062E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3883 | mm | 0.114 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 40.1899 | mm | 0.161 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 54.8767 | mm | 0.22 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
