# Zoom lens, 16 elements, 24.78 to 67.7 mm, f/2.91

- lens: US7508592B2/example-1
- source: US7508592B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.78 to 67.7
- f_number: 2.91
- half_field_deg: 41.1 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and 3
aspheric surfaces. The focal length is 24.78 to 67.7 mm at f/2.91, with a half field of 41.1 to 17.7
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

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.78 | 2.91 | 41.1 | 48.16 | 1.35 | 16.6 | 1.5 | 42.038142 |
| 2 | 51.92 | 2.91 | not given | 9.18 | 20.98 | 6.77 | 14.05 | 41.992563 |
| 3 | 67.7 | 2.91 | 17.7 | 1.85 | 28.94 | 1.6 | 24.18 | 42.041014 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.55 | 3.2 | 1.744429 / 49.5 | element 1 |
| 2 | 26.69 | 15.05 | air | asphere |
| 3 | -140 | 2.2 | 1.618 / 63.3 | element 2 |
| 4 | 170 | 0.2 | air |  |
| 5 | 59.74 | 4 | 1.86074 / 23.1 | element 3 |
| 6 | 96.63 | d6 | air |  |
| 7 | 58.54 | 0.09 | 1.55389 / 38.1 | element 4, asphere |
| 8 | 60.61 | 5.13 | 1.816 / 46.6 | element 5 |
| 9 | -4381.42 | 8.35 | air |  |
| 10 | 79.18 | 1.54 | 1.84666 / 23.8 | element 6 |
| 11 | 30.73 | 8 | 1.456 / 91.2 | element 7 |
| 12 | -637.46 | 7.59 | air |  |
| 13 | 59.59 | 4.84 | 1.882997 / 40.8 | element 8 |
| 14 | -925.95 | d14 | air |  |
| 15 | infinity | 1.65 | air | stop |
| 16 | -468.53 | 3 | 1.86074 / 23.1 | element 9 |
| 17 | -41.13 | 1.15 | 1.729157 / 54.7 | element 10 |
| 18 | 58.99 | 3.13 | air |  |
| 19 | -40.45 | 1.15 | 1.729157 / 54.7 | element 11 |
| 20 | -129.43 | d20 | air |  |
| 21 | 249.89 | 1.2 | 1.84666 / 23.8 | element 12 |
| 22 | 61.26 | 6.5 | 1.497 / 81.6 | element 13 |
| 23 | -33.18 | 0.2 | air |  |
| 24 | 499.94 | 3.25 | 1.4955 / 81.4 | element 14 |
| 25 | -150 | d25 | air | asphere |
| 26 | 37.97 | 4.8 | 1.496999 / 81.5 | element 15 |
| 27 | 337.67 | 1.4 | 1.805181 / 25.4 | element 16 |
| 28 | 69.31 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.1897 | 3.9947E-06 | -1.0319E-09 | 7.4218E-12 | -1.072E-14 | 6.806E-18 |
| 7 | -1.2229 | -1.1042E-07 | -4.2572E-10 | 2.1178E-12 | -2.0591E-15 | 0 |
| 25 | -10.5432 | 3.2539E-06 | 1.1325E-09 | 4.9837E-12 | -8.3197E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.78 | mm | 0.0991 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 51.92 | mm | 0.208 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
