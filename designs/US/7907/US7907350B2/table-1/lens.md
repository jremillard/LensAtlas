# Zoom lens, 13 elements, 6.5 to 30.6 mm, f/3.74 to 5.04

- lens: US7907350B2/table-1
- source: US7907350B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 30.6
- f_number: 3.74 to 5.04
- half_field_deg: 31.7 to 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, method for
zooming, and method for vibration reduction". It has 13 elements and 4 aspheric surfaces. The focal
length is 6.5 to 30.6 mm at f/3.74 to 5.04, with a half field of 31.7 to 6.7 degrees. The table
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
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.74 | 31.7 | 1.0357 | 11.4002 | 6.6537 | 3.8073 | 1.000306 |
| 2 | 15 | 4.15 | 13.7 | 6.6328 | 5.803 | 2.6818 | 7.7792 | 1.00059 |
| 3 | 30.6 | 5.04 | 6.7 | 10.9658 | 1.47 | 4.2525 | 6.2085 | 1.000887 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 10.9 | 2.1 | air |  |
| 3 | infinity | 10.5 | 1.804 / 46.57 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 18.955 | 2.6 | 1.49782 / 82.56 | element 2 |
| 6 | -16.8287 | 0.1 | air |  |
| 7 | 24.7775 | 1.8 | 1.7433 / 49.32 | element 3, asphere |
| 8 | -616.4597 | d8 | air |  |
| 9 | -20.9803 | 0.9 | 1.8208 / 42.71 | element 4 |
| 10 | 8.7929 | 1 | air | asphere |
| 11 | -10.4372 | 0.9 | 1.816 / 46.62 | element 5 |
| 12 | 7.3865 | 1.8 | 1.84666 / 23.78 | element 6 |
| 13 | -27.8034 | d13 | air |  |
| 14 | infinity | 0.2 | air |  |
| 15 | 10.5499 | 2.2 | 1.589129 / 61.25 | element 7, stop |
| 16 | -18.3608 | 0.3 | air | asphere |
| 17 | 8.7286 | 3.4 | 1.49782 / 82.56 | element 8 |
| 18 | -9.0124 | 0.9 | 1.785896 / 44.2 | element 9 |
| 19 | 8.5239 | d19 | air |  |
| 20 | 9.3388 | 0.9 | 1.785896 / 44.2 | element 10 |
| 21 | 5.7878 | 2.6 | 1.49782 / 82.56 | element 11 |
| 22 | -16.8053 | d22 | air | asphere |
| 23 | 72.238 | 2.3 | 1.51633 / 64.14 | element 12 |
| 24 | -7.1765 | 0.9 | 1.755199 / 27.51 | element 13 |
| 25 | 227.3969 | 4.39 | air |  |
| 26 | infinity | 1.65 | 1.54437 / 70.51 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -8.6507 | 4.888E-05 | -5.4852E-07 | 0 |
| 10 | 5.8403 | -1.3781E-03 | -7.9843E-06 | -9.5237E-06 |
| 16 | -12.6168 | -1.3988E-04 | 1.777E-06 | 0 |
| 22 | -11.1342 | -1.7154E-04 | -6.0696E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 30.6 | mm | 0.122 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
