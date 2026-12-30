# Zoom lens, 16 elements, 14.42 to 23.29 mm, f/2.91

- lens: US12578561B2/example-4
- source: US12578561B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 14.42 to 23.29
- f_number: 2.91
- half_field_deg: 57.6 to 42.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 16 elements and 4 aspheric surfaces. The focal
length is 14.42 to 23.29 mm at f/2.91, with a half field of 57.6 to 42.4 degrees. The table gives 4
positions.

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
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d28 |
|---|---|---|---|---|---|---|
| 1 | 14.42 | 2.91 | 57.6 | 19.11 | 10.68 | 22.496958 |
| 2 | 18 | not given | not given | 10.32 | 8.35 | 27.685634 |
| 3 | 20 | not given | not given | 6.94 | 7.26 | 30.52279 |
| 4 | 23.29 | 2.91 | 42.4 | 2.78 | 5.72 | 35.1377 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.5 | 3 | 1.58887 / 61.1 | element 1, asphere |
| 2 | 16.04 | 13.37 | air | asphere |
| 3 | 88.74 | 2 | 1.743104 / 49.4 | element 2 |
| 4 | 27.44 | 10 | air | asphere |
| 5 | -74.77 | 1.5 | 1.49782 / 82.6 | element 3 |
| 6 | 57.87 | 0.15 | air |  |
| 7 | 37.08 | 5.77 | 1.737999 / 32.3 | element 4 |
| 8 | -644.56 | d8 | air |  |
| 9 | 32.64 | 1.1 | 2.0006 / 25.4 | element 5 |
| 10 | 19.01 | 5.3 | 1.64769 / 33.7 | element 6 |
| 11 | 210.3 | d11 | air |  |
| 12 | 28.61 | 1.1 | 1.85 / 27 | element 7 |
| 13 | 18.19 | 6.08 | 1.59349 / 67 | element 8 |
| 14 | 522.9 | 1.95 | air |  |
| 15 | infinity | 2.88 | air | stop |
| 16 | -66.86 | 1.1 | 1.95375 / 32.3 | element 9 |
| 17 | 25.72 | 5.35 | 1.84666 / 23.7 | element 10 |
| 18 | -78.7 | 0.4 | air |  |
| 19 | 24.36 | 6.27 | 1.49782 / 82.6 | element 11 |
| 20 | -54.74 | 0.15 | air |  |
| 21 | 43.1 | 1.1 | 1.83481 / 42.7 | element 12 |
| 22 | 16.9 | 4.4 | 1.49782 / 82.6 | element 13 |
| 23 | 73.95 | 0.2 | air |  |
| 24 | 31.23 | 5.73 | 1.49782 / 82.6 | element 14 |
| 25 | -23.2 | 1.1 | 1.83481 / 42.7 | element 15 |
| 26 | 55.41 | 3.93 | air |  |
| 27 | -68.43 | 2 | 1.85108 / 40.1 | element 16, asphere |
| 28 | -54.15 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.5E-06 | -3.56E-09 | 2.17E-12 | -5.59E-16 | 0 |
| 2 | -1 | 3.63E-06 | 7.91E-09 | 2.28E-11 | -1.36E-13 | 1.21E-16 |
| 4 | -1 | 2.15E-05 | 2.23E-08 | 2.16E-11 | 1.77E-13 | -1E-16 |
| 27 | 0 | -2.41E-05 | -4.89E-08 | -1.02E-10 | -7.59E-13 | -3.14E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.42 | mm | 0.0577 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.54 | mm | 0.0902 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 57.6 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.74 | mm | 0.111 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.59 | mm | 0.122 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 23.29 | mm | 0.0932 | printed | lens table of Example 4 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 35.22 | mm | 0.141 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
