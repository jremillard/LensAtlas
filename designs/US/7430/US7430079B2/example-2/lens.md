# Zoom lens, 8 elements, 6.73 to 64.39 mm, f/2.8 to 5.33

- lens: US7430079B2/example-2
- source: US7430079B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.73 to 64.39
- f_number: 2.8 to 5.33
- half_field_deg: 33.465 to 3.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging system using the same".
It has 8 elements and 8 aspheric surfaces. The focal length is 6.73 to 64.39 mm at f/2.8 to 5.33.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.73 | 2.8 | 33.465 | 1 | 23.12 | 3.1 | 10.05 |
| 2 | 21.39 | 3.36 | 9.865 | 9.75 | 9.07 | 5.35 | 12.59 |
| 3 | 64.39 | 5.33 | 3.36 | 13.81 | 1.4 | 27.59 | 4.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.809 | 1 | 2.0017 / 20.64 | element 1 |
| 2 | 16.163 | 4.1 | 1.76802 / 49.24 | element 2 |
| 3 | -117.361 | d3 | air | asphere |
| 4 | -15.37 | 1 | 1.8061 / 40.92 | element 3, asphere |
| 5 | 8.729 | 2.6 | air | asphere |
| 6 | 24.332 | 0.8 | 1.8061 / 40.92 | element 4, asphere |
| 7 | 9.689 | 2.4 | 2.0017 / 20.64 | element 5 |
| 8 | 35.185 | d8 | air |  |
| 9 | infinity | -1 | air | stop |
| 10 | 5.112 | 3.1 | 1.497 / 81.54 | element 6, asphere |
| 11 | -111.184 | 0.1 | air | asphere |
| 12 | 6.163 | 0.45 | 1.84666 / 23.78 | element 7 |
| 13 | 4.167 | d13 | air |  |
| 14 | 29.093 | 2.2 | 1.497 / 81.54 | element 8, asphere |
| 15 | -23.912 | d15 | air | asphere |
| 16 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.53316E-06 | -1.21007E-08 | 3.56951E-11 | 0 |
| 4 | 0 | 4.32539E-04 | -3.97769E-06 | 2.06282E-08 | 0 |
| 5 | 0 | 5.18041E-05 | 1.25895E-05 | -5.39018E-08 | 0 |
| 6 | 0 | -5.28943E-05 | 7.5578E-06 | -2.89516E-08 | 0 |
| 10 | -0.943 | 3.40587E-04 | -3.06992E-06 | 2.74113E-07 | -1.68783E-08 |
| 11 | 2.757 | 1.04729E-04 | -9.4826E-06 | 1.90465E-07 | -1.22181E-08 |
| 14 | -1.077 | -2.57269E-04 | -6.53299E-06 | -1.62104E-07 | -2.1417E-09 |
| 15 | 0 | -2.59178E-04 | -5.19174E-06 | -3.14738E-07 | 4.88098E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.73 | mm | 0.0269 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 21.39 | mm | 0.0856 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 64.39 | mm | 0.258 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
