# Zoom lens, 12 elements, 4.7 to 44.7 mm, f/3.42 to 5.72

- lens: US8599492B2/example-2
- source: US8599492B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 44.7
- f_number: 3.42 to 5.72
- half_field_deg: 40.5 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 4.7 to 44.7 mm at f/3.42 to 5.72, with a half field of 40.5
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
| 1 | 4.7 | 3.42 | 40.5 | 0.6 | 14.84 | 1.03 | 6.44 | 1.011062 |
| 2 | 14.5 | 4.47 | 15.5 | 7.44 | 3.34 | 1.61 | 10.84 | 1.006152 |
| 3 | 44.7 | 5.72 | 5 | 16.81 | 1.14 | 16.03 | 3.09 | 1.01918 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.003 | 0.7 | 1.846663 / 23.7 | element 1 |
| 2 | 13.434 | 0.01 | 1.514 / 42.8 | element 2 |
| 3 | 13.434 | 4.71 | 1.496997 / 81.6 | element 3 |
| 4 | -128.866 | d4 | air | asphere |
| 5 | -179.392 | 0.7 | 1.883 / 40.8 | element 4 |
| 6 | 6.275 | 3.13 | air |  |
| 7 | -33.57 | 0.55 | 1.548137 / 45.8 | element 5 |
| 8 | 7.482 | 0.01 | 1.514 / 42.8 | element 6 |
| 9 | 7.482 | 2.64 | 1.92286 / 20.8 | element 7 |
| 10 | 27.448 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 5.216 | 2.01 | 1.72916 / 54.6 | element 8 |
| 13 | -23.471 | 0.01 | 1.514 / 42.8 | element 9 |
| 14 | -23.471 | 0.5 | 1.784719 / 25.7 | element 10 |
| 15 | 9.538 | 1.15 | air |  |
| 16 | 41.22 | 1 | 1.883 / 40.8 | element 11, asphere |
| 17 | 123.18 | d17 | air | asphere |
| 18 | 12.598 | 1.81 | 1.496997 / 81.6 | element 12, asphere |
| 19 | -101.438 | d19 | air | asphere |
| 20 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 1.895E-05 | -5.322E-09 | -5.387E-10 | 7.504E-12 | -3.565E-14 |
| 16 | 0 | -4.268E-04 | 6.707E-05 | 4.144E-06 | -1.379E-07 | 0 |
| 17 | -1 | 8.274E-04 | 9.818E-05 | 9.399E-06 | 0 | 0 |
| 18 | -1 | -7.986E-05 | -2.982E-05 | -3.121E-07 | 0 | 0 |
| 19 | -1 | 4.39E-05 | -5.332E-05 | 3.53E-07 | -4.469E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.001 | mm | 0.013 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.5 | mm | 0.058 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.001 | mm | 0.00725 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 44.7 | mm | 0.179 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.001 | mm | 0.0224 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
