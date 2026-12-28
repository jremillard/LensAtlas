# Zoom lens, 21 elements, 4.85 to 173.44 mm, f/1.63 to 4

- lens: US10656399B2/example-4
- source: US10656399B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 173.44
- f_number: 1.63 to 4
- half_field_deg: 33.83 to 1.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 21 elements and 3 aspheric surfaces. The focal length is
4.85 to 173.44 mm at f/1.63 to 4, with a half field of 33.83 to 1.01 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d18 | d26 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 1.63 | 33.825 | 0.6 | 50.04 | 19.82 | 5.81 |
| 2 | 28.43 | 2.87 | 6.165 | 34.01 | 16.63 | 8.86 | 16.78 |
| 3 | 173.44 | 4 | 1.015 | 49.49 | 1.15 | 22.11 | 3.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 303.491 | 1.46 | 1.7725 / 49.6 | element 1 |
| 2 | 68.178 | 11.95 | 1.43875 / 94.93 | element 2 |
| 3 | -120.201 | 0.2 | air |  |
| 4 | -412.807 | 1 | 1.734 / 51.47 | element 3 |
| 5 | 64.262 | 8.54 | 1.43875 / 94.93 | element 4 |
| 6 | -183.839 | 0.1 | air |  |
| 7 | 60.295 | 7.61 | 1.43875 / 94.93 | element 5 |
| 8 | -221.602 | 0.1 | air |  |
| 9 | 46.329 | 6.34 | 1.72916 / 54.68 | element 6 |
| 10 | 87.257 | d10 | air |  |
| 11 | 130.5 | 1.1 | 1.80139 / 45.45 | element 7, asphere |
| 12 | 9.885 | 4.59 | air |  |
| 13 | -12.135 | 0.52 | 1.72916 / 54.68 | element 8 |
| 14 | -197.219 | 0.2 | air |  |
| 15 | 53.722 | 2.4 | 1.92119 / 23.96 | element 9 |
| 16 | -25.559 | 0.82 | air |  |
| 17 | -15.814 | 0.5 | 1.43875 / 94.93 | element 10 |
| 18 | 1866.84 | d18 | air |  |
| 19 | infinity | 1.1 | air | stop |
| 20 | 27.319 | 5 | 1.497 / 81.54 | element 11, asphere |
| 21 | -79.395 | 1.41 | air | asphere |
| 22 | 60.427 | 0.7 | 1.7725 / 49.6 | element 12 |
| 23 | 41.717 | 4.3 | 1.43875 / 94.93 | element 13 |
| 24 | -23.433 | 0.2 | air |  |
| 25 | -208.826 | 0.6 | 1.72916 / 54.68 | element 14 |
| 26 | 31.122 | d26 | air |  |
| 27 | 30.089 | 3.5 | 1.43875 / 94.93 | element 15 |
| 28 | -28.858 | 0.1 | air |  |
| 29 | 21.149 | 3.15 | 1.43875 / 94.93 | element 16 |
| 30 | -37.098 | 0.6 | 1.8044 / 39.59 | element 17 |
| 31 | 120 | d31 | air |  |
| 32 | 31.728 | 0.7 | 1.816 / 46.62 | element 18 |
| 33 | 7.957 | 3.39 | 1.53172 / 48.84 | element 19 |
| 34 | -114.251 | 0.8 | air |  |
| 35 | 13.892 | 0.8 | 1.72916 / 54.68 | element 20 |
| 36 | 7 | 2.5 | 1.43875 / 94.93 | element 21 |
| 37 | 76.08 | 4.45 | air |  |
| 38 | infinity | 2.12 | 1.51633 / 64.14 |  |
| 39 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 3.73016E-05 | -2.44611E-07 | 1.05667E-09 |
| 20 | 0 | -5.41756E-06 | -2.01787E-09 | 0 |
| 21 | 0 | 3.81261E-05 | 3.24222E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.825 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 28.43 | mm | 0.114 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 173.44 | mm | 0.694 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
