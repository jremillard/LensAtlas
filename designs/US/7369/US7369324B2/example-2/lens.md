# Zoom lens, 10 elements, 18.5 to 53 mm, f/3.56 to 5.77

- lens: US7369324B2/example-2
- source: US7369324B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53
- f_number: 3.56 to 5.77
- half_field_deg: 39.75 to 15.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 10 elements and one
aspheric surface. The focal length is 18.5 to 53 mm at f/3.56 to 5.77, with a half field of 39.75 to
15.58 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.56 | 39.75 | 35.21308 | 6.37801 | 10.89301 | 38.800195 |
| 2 | 32 | 4.3 | 24.98 | 13.70062 | 11.40945 | 4.85577 | 51.491536 |
| 3 | 53 | 5.77 | 15.58 | 2 | 11.8345 | 2 | 75.448154 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.5866 | 2 | 1.733997 / 51.47 | element 1 |
| 2 | 13.4045 | 11.8238 | air | asphere |
| 3 | -504.9226 | 2 | 1.696797 / 55.53 | element 2 |
| 4 | 39.4937 | 0.2 | air |  |
| 5 | 25.1012 | 3.5863 | 1.84666 / 23.78 | element 3 |
| 6 | 50.2027 | d6 | air |  |
| 7 | -360.943 | 1.7862 | 1.531717 / 48.84 | element 4 |
| 8 | -31.7692 | 0.2612 | air |  |
| 9 | 23.8487 | 2.8422 | 1.567322 / 42.82 | element 5 |
| 10 | -33.4431 | 1.1 | 1.84666 / 23.78 | element 6 |
| 11 | 221.2217 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | -62.3107 | 1.1 | 1.48749 / 70.23 | element 7 |
| 14 | 39.3483 | d14 | air |  |
| 15 | -138.0346 | 2.452 | 1.51633 / 64.14 | element 8 |
| 16 | -30.9832 | 0.2 | air |  |
| 17 | 159.2719 | 3.853 | 1.563839 / 60.66 | element 9 |
| 18 | -26.2989 | 0.8112 | air |  |
| 19 | -21.5719 | 1.2 | 1.84666 / 23.78 | element 10 |
| 20 | -30.5941 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3524 | 1.1728E-06 | -5.1866E-06 | 3.3694E-06 | -3.3543E-07 | 1.5349E-09 | -5.242E-12 | 9.3297E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 32 | mm | 0.128 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 53 | mm | 0.212 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
