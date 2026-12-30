# Zoom lens, 10 elements, 4.6 to 43.7 mm, f/3.49 to 5.84

- lens: US8599492B2/example-6
- source: US8599492B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6 to 43.7
- f_number: 3.49 to 5.84
- half_field_deg: 41 to 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 10 elements and 5
aspheric surfaces. The focal length is 4.6 to 43.7 mm at f/3.49 to 5.84, with a half field of 41
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6 | 3.49 | 41 | 0.62 | 14.82 | 2.48 | 3.43 | 0.989807 |
| 2 | 14.2 | 4.79 | 16 | 8.8 | 4.36 | 2.39 | 8.53 | 0.954704 |
| 3 | 43.7 | 5.84 | 5.5 | 20.38 | 1.1 | 12.03 | 2.98 | 0.893464 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.388 | 0.7 | 1.903658 / 31.3 | element 1 |
| 2 | 18.168 | 0.01 | air |  |
| 3 | 18.168 | 2.25 | 1.496997 / 81.6 | element 2 |
| 4 | 31.85 | 0.2 | air |  |
| 5 | 19.24 | 3.61 | 1.589129 / 61.2 | element 3 |
| 6 | -163.925 | d6 | air | asphere |
| 7 | -102.448 | 0.7 | 1.903658 / 31.3 | element 4 |
| 8 | 5.929 | 2.56 | air |  |
| 9 | -313.703 | 0.55 | 1.516798 / 64.1 | element 5 |
| 10 | 6.265 | 0.01 | air |  |
| 11 | 6.265 | 1.81 | 1.92286 / 20.8 | element 6 |
| 12 | 17.66 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 3.959 | 3.41 | 1.589129 / 61.2 | element 7 |
| 15 | -35.162 | 0.01 | air |  |
| 16 | -35.162 | 0.5 | 1.92286 / 20.8 | element 8 |
| 17 | 13.074 | 0.7 | air |  |
| 18 | 7.035 | 1 | 1.903658 / 31.3 | element 9, asphere |
| 19 | 6.661 | d19 | air | asphere |
| 20 | 19.907 | 1.49 | 1.496997 / 81.6 | element 10, asphere |
| 21 | -51.994 | d21 | air | asphere |
| 22 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 8.279E-06 | 1.099E-09 | -2.208E-11 | -9.045E-14 | 3.623E-14 |
| 18 | 0 | -6.186E-03 | -8.029E-04 | 1.253E-05 | -7.88E-06 | 0 |
| 19 | 0 | -3.875E-03 | -7.285E-04 | 5.481E-05 | 0 | 0 |
| 20 | 0 | -1.085E-03 | 6.086E-05 | -6.334E-06 | 0 | 0 |
| 21 | 0 | -1.15E-03 | 4.809E-05 | -6.239E-06 | 5.859E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.001 | mm | 0.015 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 14.2 | mm | 0.0568 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 43.7 | mm | 0.175 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
