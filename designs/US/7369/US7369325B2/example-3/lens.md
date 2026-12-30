# Zoom lens, 11 elements, 6.455 to 73 mm, f/2.8 to 4.6

- lens: US7369325B2/example-3
- source: US7369325B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.455 to 73
- f_number: 2.8 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High zoom ratio zoom lens system". It has 11
elements and 2 aspheric surfaces. The focal length is 6.455 to 73 mm at f/2.8 to 4.6. The table
gives 3 positions.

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
| 1 | 6.45456 | 2.8 | not given | 1.2377 | 21.41216 | 5.12179 | 4.00252 | 2.917036 |
| 2 | 36 | not given | not given | 30.27108 | 5.3944 | 9.86494 | 7.1866 | 2.916805 |
| 3 | 73 | 4.6 | not given | 34.87241 | 0.9262 | 22.349 | 2.51739 | 2.91647 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.3671 | 1.3 | 2.00069 / 25.46 | element 1 |
| 2 | 40.5047 | 4.2 | 1.49782 / 82.56 | element 2 |
| 3 | -229.3012 | 0.1 | air |  |
| 4 | 40.3105 | 3.3 | 1.86994 / 39.82 | element 3 |
| 5 | 302.7015 | d5 | air |  |
| 6 | -969.6596 | 1 | 1.76684 / 46.83 | element 4 |
| 7 | 6.4483 | 2.7 | air | asphere |
| 8 | -18.4419 | 1 | 1.816 / 46.63 | element 5 |
| 9 | 59.6186 | 0.6191 | air |  |
| 10 | 18.7501 | 2 | 1.84666 / 23.82 | element 6 |
| 11 | -56.0348 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 12.3233 | 2 | 1.58313 / 59.56 | element 7, asphere |
| 14 | -93.1301 | 0.8468 | air |  |
| 15 | 7.0019 | 2.4 | 1.49782 / 82.56 | element 8 |
| 16 | 151.4598 | 0.7073 | air |  |
| 17 | 77.5884 | 1 | 1.85026 / 32.35 | element 9 |
| 18 | 6.0577 | 1 | air |  |
| 19 | 50.2973 | 1.5 | 1.49782 / 82.56 | element 10 |
| 20 | -16.3952 | d20 | air |  |
| 21 | 13.1485 | 1.7 | 1.49782 / 82.56 | element 11 |
| 22 | 61.977 | d22 | air |  |
| 23 | infinity | 1.65 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 7 | -0.2017 | -1.4887E-06 | 6.8229E-09 |
| 13 | -1.4909 | -3.5878E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45456 | mm | 0.0258 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 36 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 73 | mm | 0.292 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
