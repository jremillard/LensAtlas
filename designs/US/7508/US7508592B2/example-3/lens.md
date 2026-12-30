# Zoom lens, 17 elements, 24.78 to 67.7 mm, f/2.92

- lens: US7508592B2/example-3
- source: US7508592B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.78 to 67.7
- f_number: 2.92
- half_field_deg: 41.1 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements and 3
aspheric surfaces. The focal length is 24.78 to 67.7 mm at f/2.92, with a half field of 41.1 to 17.7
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
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.78 | 2.92 | 41.1 | 48.09 | 1.35 | 16.45 | 1.3 | 41.556683 |
| 2 | 52 | 2.92 | not given | 9.21 | 18.9 | 6.51 | 14.47 | 41.528832 |
| 3 | 67.7 | 2.92 | 17.7 | 1.85 | 26.53 | 1.6 | 23.86 | 41.610913 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.77 | 3 | 1.744429 / 49.52 | element 1 |
| 2 | 27.48 | 14.5 | air | asphere |
| 3 | -140 | 2.2 | 1.618 / 63.33 | element 2 |
| 4 | 170 | 0.2 | air |  |
| 5 | 52.25 | 4 | 1.84666 / 23.78 | element 3 |
| 6 | 69.81 | d6 | air |  |
| 7 | 60.5 | 0.1 | 1.55389 / 38.09 | element 4, asphere |
| 8 | 63.21 | 4.78 | 1.772499 / 49.6 | element 5 |
| 9 | 12779.25 | 5.4 | air |  |
| 10 | 111.76 | 1.75 | 1.761821 / 26.52 | element 6 |
| 11 | 30.78 | 8.4 | 1.49782 / 82.56 | element 7 |
| 12 | -209.11 | 7.53 | air |  |
| 13 | 61.32 | 4.7 | 1.882997 / 40.76 | element 8 |
| 14 | -438.25 | d14 | air |  |
| 15 | infinity | 1.65 | air | stop |
| 16 | -669.73 | 3.4 | 1.84666 / 23.78 | element 9 |
| 17 | -36.02 | 1.1 | 1.696797 / 55.53 | element 10 |
| 18 | 60.85 | 3.05 | air |  |
| 19 | -42.21 | 1.05 | 1.729157 / 54.68 | element 11 |
| 20 | -274.34 | d20 | air |  |
| 21 | 234.05 | 1.1 | 1.805181 / 25.42 | element 12 |
| 22 | 42.64 | 7.14 | 1.49782 / 82.56 | element 13 |
| 23 | -33.19 | 0.2 | air |  |
| 24 | -605.58 | 2.5 | 1.772499 / 49.6 | element 14 |
| 25 | -136.8 | 0.08 | 1.55389 / 38.09 | element 15 |
| 26 | -130.93 | d26 | air | asphere |
| 27 | 40.74 | 5.15 | 1.49782 / 82.56 | element 16 |
| 28 | -910.23 | 1.4 | 1.805181 / 25.42 | element 17 |
| 29 | 87.9 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.1528 | 3.7704E-06 | -5.3623E-10 | 6.7695E-12 | -1.0431E-14 | 7.4566E-18 |
| 7 | -1.1852 | -4.3765E-07 | -2.3315E-10 | 2.3862E-12 | -2.8617E-15 | 0 |
| 26 | 10.437 | 2.8992E-06 | 3.8341E-09 | -1.2929E-11 | 2.185E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.78 | mm | 0.0991 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 52 | mm | 0.208 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
