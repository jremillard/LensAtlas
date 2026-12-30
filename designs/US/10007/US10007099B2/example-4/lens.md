# Zoom lens, 14 elements, 14.26 to 99.06 mm, f/3.6 to 5.5

- lens: US10007099B2/example-4
- source: US10007099B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.26 to 99.06
- f_number: 3.6 to 5.5
- half_field_deg: 37.18 to 6.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Variable-magnification optical system, imaging
optical device, and digital appliance". It has 14 elements and 4 aspheric surfaces. The focal length
is 14.26 to 99.06 mm at f/3.6 to 5.5, with a half field of 37.18 to 6.23 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.26 | 3.6 | 37.184 | 2.178 | 26.288 | 2.387 | 3.661 | 13.5 | 1.069015 |
| 2 | 37.58 | 5 | 16.054 | 13.391 | 9.032 | 4.195 | 8.061 | 17.688 | 1.148575 |
| 3 | 99.06 | 5.5 | 6.231 | 29.559 | 2.379 | 14.395 | 2 | 13.688 | 0.96633 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.068 | 1.2 | 1.8467 / 23.78 | element 1 |
| 2 | 35.333 | 5.32 | 1.497 / 81.61 | element 2 |
| 3 | 482.141 | 0.1 | air |  |
| 4 | 39.209 | 4.129 | 1.6968 / 55.46 | element 3 |
| 5 | 183.047 | d5 | air |  |
| 6 | -6788.303 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 10.292 | 4.753 | air |  |
| 8 | -34.335 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 32.325 | 0.1 | air |  |
| 10 | 21.895 | 2.847 | 1.9229 / 20.88 | element 6 |
| 11 | -104.275 | d11 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 15.819 | 4.124 | 1.7308 / 40.5 | element 7, asphere |
| 14 | -50.999 | 2.696 | air | asphere |
| 15 | -38.375 | 0.8 | 1.9037 / 31.31 | element 8 |
| 16 | 13.826 | 6.345 | 1.497 / 81.61 | element 9 |
| 17 | -12.402 | d17 | air |  |
| 18 | 224178.55 | 4.2 | 1.5831 / 59.46 | element 10, asphere |
| 19 | -33.203 | 2 | 1.882 / 37.22 | element 11 |
| 20 | -34.848 | d20 | air | asphere |
| 21 | -45.157 | 0.8 | 1.883 / 40.8 | element 12 |
| 22 | 24.457 | 0.963 | 1.497 / 81.61 | element 13 |
| 23 | 23.855 | 1.604 | air |  |
| 24 | 28.021 | 3.034 | 1.6541 / 39.68 | element 14 |
| 25 | -101.53 | d25 | air |  |
| 26 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 2.0212E-05 | 4.4038E-07 | 1.2928E-08 |
| 14 | 0 | 9.602E-05 | 7.0304E-07 | 1.656E-08 |
| 18 | 0 | -8.8546E-05 | 2.7168E-08 | 0 |
| 20 | 0 | -5.0144E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.26 | mm | 0.057 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.05 | mm | 0.025 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.184 deg, position 1 | 9.729 | mm | 0.195 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 37.58 | mm | 0.15 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 99.06 | mm | 0.396 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
