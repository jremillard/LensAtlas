# Zoom lens, 11 elements, 6.455 to 61 mm, f/2.8 to 4.7

- lens: US7369325B2/example-2
- source: US7369325B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.455 to 61
- f_number: 2.8 to 4.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High zoom ratio zoom lens system". It has 11
elements and 2 aspheric surfaces. The focal length is 6.455 to 61 mm at f/2.8 to 4.7. The table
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.45456 | 2.8 | not given | 1.2377 | 19.86637 | 5.97265 | 1.30843 | 2.492541 |
| 2 | 30 | not given | not given | 23.861 | 5.07968 | 8.7177 | 5.1017 | 2.492488 |
| 3 | 61 | 4.7 | not given | 28.52458 | 0.65039 | 19.29477 | 1.31355 | 2.492344 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.5689 | 1.2 | 2.0033 / 28.27 | element 1 |
| 2 | 46.7928 | 3.8 | 1.518601 / 69.98 | element 2 |
| 3 | -68.1499 | 0.1 | air |  |
| 4 | 31.3282 | 2.5 | 1.748099 / 52.3 | element 3 |
| 5 | 99.7504 | d5 | air |  |
| 6 | -457.776 | 1 | 1.76684 / 46.83 | element 4 |
| 7 | 6.5782 | 2.5 | air | asphere |
| 8 | -21.3438 | 1 | 1.816 / 46.63 | element 5 |
| 9 | 36.7963 | 0.3 | air |  |
| 10 | 15.2216 | 2 | 1.808095 / 22.76 | element 6 |
| 11 | -79.6271 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 12.494 | 2.1 | 1.58313 / 59.56 | element 7, asphere |
| 14 | -25.9498 | 0.1 | air |  |
| 15 | 5.4588 | 2.8 | 1.49782 / 82.56 | element 8 |
| 16 | 32.2366 | 1 | 1.85026 / 32.35 | element 9 |
| 17 | 4.6464 | 1.1 | air |  |
| 18 | 27.9391 | 1.7 | 1.49782 / 82.56 | element 10 |
| 19 | -30.2282 | d19 | air |  |
| 20 | 11.3835 | 1.7 | 1.49782 / 82.56 | element 11 |
| 21 | 34.897 | d21 | air |  |
| 22 | infinity | 1.65 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 7 | -0.1323 | 2.0814E-06 | -6.5176E-08 |
| 13 | -2.0071 | -6.7893E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45456 | mm | 0.0258 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 61 | mm | 0.244 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
