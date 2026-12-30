# Zoom lens, 14 elements, 14 to 100 mm, f/3.6 to 5.7

- lens: US10007099B2/example-5
- source: US10007099B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 100
- f_number: 3.6 to 5.7
- half_field_deg: 37.69 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Variable-magnification optical system, imaging
optical device, and digital appliance". It has 14 elements and 4 aspheric surfaces. The focal length
is 14 to 100 mm at f/3.6 to 5.7, with a half field of 37.69 to 6.17 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d22 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14 | 3.6 | 37.686 | 1.324 | 21.043 | 7.911 | 2.802 | 11.554 | 1.074176 |
| 2 | 37.422 | 5 | 16.119 | 12.639 | 8.844 | 6.367 | 4.346 | 22.038 | 1.0487 |
| 3 | 100 | 5.7 | 6.173 | 24.576 | 1.97 | 8.513 | 2.2 | 27.417 | 0.979118 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.898 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 32.654 | 6.169 | 1.497 / 81.61 | element 2 |
| 3 | 272.082 | 0.3 | air |  |
| 4 | 32.035 | 4.572 | 1.6968 / 55.48 | element 3 |
| 5 | 109.041 | d5 | air |  |
| 6 | 269.01 | 1.2 | 1.91082 / 35.25 | element 4 |
| 7 | 9.488 | 5.286 | air |  |
| 8 | -219.618 | 0.8 | 1.7725 / 49.65 | element 5 |
| 9 | 25.498 | 0.504 | air |  |
| 10 | 23.223 | 2.903 | 1.84666 / 23.78 | element 6, asphere |
| 11 | -80.599 | 1 | air | asphere |
| 12 | -46.624 | 0.8 | 1.83481 / 42.72 | element 7 |
| 13 | 33.992 | 1.609 | 1.84666 / 23.78 | element 8 |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 0.93 | air | stop |
| 16 | 10.618 | 3.818 | 1.73077 / 40.5 | element 9, asphere |
| 17 | -82.008 | 1.817 | air | asphere |
| 18 | -89.945 | 1.057 | 1.90366 / 31.31 | element 10 |
| 19 | 7.459 | 4.867 | 1.497 / 81.61 | element 11 |
| 20 | -24.493 | d20 | air |  |
| 21 | 30.345 | 2.867 | 1.58313 / 59.38 | element 12, asphere |
| 22 | -51.375 | d22 | air | asphere |
| 23 | -72.731 | 1 | 1.83481 / 42.72 | element 13 |
| 24 | 20.048 | 1.834 | 1.6727 / 32.17 | element 14 |
| 25 | 73.09 | d25 | air |  |
| 26 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.26008E-06 | -1.12461E-07 | -7.12245E-09 |
| 11 | 0 | -4.13799E-05 | -1.90824E-07 | -8.43392E-09 |
| 16 | 0 | -3.83814E-05 | -1.45574E-08 | 4.00546E-09 |
| 17 | 0 | 3.32806E-05 | 3.50436E-07 | 2.45802E-09 |
| 21 | 0 | -8.40535E-05 | -2.14381E-06 | 0 |
| 22 | 0 | -8.48713E-05 | -2.02828E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.076 | mm | 0.007 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.686 deg, position 1 | 9.704 | mm | 0.194 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 37.422 | mm | 0.15 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.054 | mm | 0.0187 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.991 | mm | 0.05 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric rows of surfaces 21 and 22 were lost and were added in the second check.
