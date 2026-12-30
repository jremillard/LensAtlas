# Zoom lens, 17 elements, 18.7 to 188 mm, f/3.64 to 6.97

- lens: US9519155B2/example-5
- source: US9519155B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.7 to 188
- f_number: 3.64 to 6.97
- half_field_deg: 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus and method for
manufacturing the optical system". It has 17 elements and 2 aspheric surfaces. The focal length is
18.7 to 188 mm at f/3.64 to 6.97, with a half field of 6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 18.7 | 3.64 | 6 | 1 | 24.8 | 1.5 | 38.681313 |
| 2 | 70.1 | 5.6 | not given | 36 | 8.7 | 1.9 | 71.408454 |
| 3 | 188 | 6.97 | not given | 56.8 | 1 | 3.7 | 93.644567 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.265 | 1.4 | 1.834 / 37.18 | element 1 |
| 2 | 63.25833 | 9.2 | 1.49782 / 82.57 | element 2 |
| 3 | -305.56559 | 0.12 | air |  |
| 4 | 58.40597 | 6.4 | 1.49782 / 82.57 | element 3 |
| 5 | 444.97253 | d5 | air |  |
| 6 | 45.03974 | 1.2 | 1.77377 / 47.25 | element 4, asphere |
| 7 | 11.11015 | 6.4 | air |  |
| 8 | -24.09331 | 1 | 1.883 / 40.66 | element 5 |
| 9 | 68.33997 | 0.15 | air |  |
| 10 | 31.75544 | 4.22 | 1.84666 / 23.78 | element 6 |
| 11 | -28.74651 | 1.05 | air |  |
| 12 | -17.39728 | 1 | 1.804 / 46.6 | element 7 |
| 13 | -38.14366 | d13 | air |  |
| 14 | infinity | 1.63 | air | stop |
| 15 | 26.85327 | 3.18 | 1.49782 / 82.57 | element 8 |
| 16 | -48.92537 | 0.12 | air |  |
| 17 | 28.73946 | 4.26 | 1.49782 / 82.57 | element 9 |
| 18 | -24.20835 | 0.9 | 1.80518 / 25.4 | element 10 |
| 19 | -150.19371 | d19 | air |  |
| 20 | -200 | 0.8 | 1.741 / 52.77 | element 11 |
| 21 | 19.52804 | 2.5 | 1.80518 / 25.44 | element 12 |
| 22 | 66.76603 | 2 | air |  |
| 23 | -500 | 0.8 | 1.72916 / 54.61 | element 13 |
| 24 | 68.99538 | 1.2 | air |  |
| 25 | 184.90012 | 1.9 | 1.5168 / 63.88 | element 14 |
| 26 | -57.41433 | 2.3 | air |  |
| 27 | -29.69333 | 3 | 1.49697 / 82.47 | element 15 |
| 28 | -23.59223 | 0.08 | air | asphere |
| 29 | 52.67285 | 4.25 | 1.48749 / 70.31 | element 16 |
| 30 | -20.13027 | 1.4 | air |  |
| 31 | -15.95804 | 1.63 | 1.834 / 37.18 | element 17 |
| 32 | -35.63406 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -43.8927 | 6.52E-05 | -4.25E-07 | 2.51E-09 | -9.91E-12 | 1.83E-14 |
| 28 | -8.2004 | -7.79E-05 | 4.39E-07 | -4.25E-09 | 3.18E-11 | -1.36E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.7 | mm | 0.0748 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.7 | mm | 0.155 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 70.1 | mm | 0.28 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 188 | mm | 0.752 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
