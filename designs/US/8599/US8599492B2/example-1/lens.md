# Zoom lens, 12 elements, 4.7 to 44.7 mm, f/3.48 to 5.81

- lens: US8599492B2/example-1
- source: US8599492B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 44.7
- f_number: 3.48 to 5.81
- half_field_deg: 40.5 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 4.7 to 44.7 mm at f/3.48 to 5.81, with a half field of 40.5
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
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 3.48 | 40.5 | 0.6 | 16.6 | 3.89 | 3.09 | 1.022053 |
| 2 | 14.5 | 4.65 | 15.5 | 6.99 | 4.97 | 2.65 | 9.58 | 1.015896 |
| 3 | 44.7 | 5.81 | 5 | 15.58 | 1.08 | 13.05 | 4.14 | 1.0111 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.623 | 0.7 | 1.92286 / 20.8 | element 1 |
| 2 | 13.481 | 0.01 | 1.514 / 42.8 | element 2 |
| 3 | 13.481 | 3.9 | 1.496997 / 81.6 | element 3 |
| 4 | -111.308 | d4 | air | asphere |
| 5 | -119.829 | 0.7 | 1.903658 / 31.3 | element 4 |
| 6 | 6.002 | 2.96 | air |  |
| 7 | -23.074 | 0.55 | 1.516798 / 64.1 | element 5 |
| 8 | 7.351 | 0.01 | 1.514 / 42.8 | element 6 |
| 9 | 7.351 | 1.77 | 1.92286 / 20.8 | element 7 |
| 10 | 28.344 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 3.98 | 4.11 | 1.516798 / 64.1 | element 8 |
| 13 | -10 | 0.01 | 1.514 / 42.8 | element 9 |
| 14 | -10 | 0.5 | 1.805181 / 25.4 | element 10 |
| 15 | 25.752 | 0.53 | air |  |
| 16 | 7.854 | 1.03 | 1.903658 / 31.3 | element 11, asphere |
| 17 | 7.493 | d17 | air | asphere |
| 18 | 59.997 | 1.36 | 1.496997 / 81.6 | element 12, asphere |
| 19 | -21.451 | d19 | air | asphere |
| 20 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | 2.099E-05 | -1.023E-08 | -4.469E-10 | 5.242E-12 | -2.257E-14 |
| 16 | -1 | -6.147E-03 | -7.521E-04 | 1.299E-05 | -8.256E-06 | 0 |
| 17 | -1 | -4.454E-03 | -6.724E-04 | 3.996E-05 | 0 | 0 |
| 18 | -1 | -1.158E-03 | 3.294E-05 | -4.467E-06 | 0 | 0 |
| 19 | -1 | -1.11E-03 | 2.548E-05 | -3.541E-06 | 1.106E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.001 | mm | 0.027 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 14.5 | mm | 0.058 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.001 | mm | 0.019 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 44.7 | mm | 0.179 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.001 | mm | 0.0224 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
