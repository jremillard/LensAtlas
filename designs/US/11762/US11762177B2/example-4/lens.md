# Zoom lens, 18 elements, 3.79 to 100.1 mm, f/1.65 to 4.94

- lens: US11762177B2/example-4
- source: US11762177B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.79 to 100.1
- f_number: 1.65 to 4.94
- half_field_deg: 40.19 to 1.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 2 aspheric surfaces. The focal length is 3.79 to 100.1 mm at
f/1.65 to 4.94, with a half field of 40.19 to 1.83 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.79 | 1.65 | 40.19 | 0.51 | 41.29 | 14.83 | 2.47 | 2.04 | 4.774603 |
| 2 | 37.34 | 3 | 4.9 | 33.15 | 8.65 | 1.38 | 13.37 | 4.59 | 4.761814 |
| 3 | 100.1 | 4.94 | 1.83 | 40.31 | 1.49 | 1.4 | 12.58 | 5.36 | 4.761745 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 424.243 | 1.6 | 1.83481 / 42.7 | element 1 |
| 2 | 42.516 | 7.1 | 1.497 / 81.5 | element 2 |
| 3 | -182.391 | 0.15 | air |  |
| 4 | 52.351 | 4.32 | 1.497 / 81.5 | element 3 |
| 5 | -846.871 | 0.1 | air |  |
| 6 | 41.596 | 4.21 | 1.497 / 81.5 | element 4 |
| 7 | 423.668 | d7 | air |  |
| 8 | 3297.222 | 0.8 | 1.83481 / 42.7 | element 5 |
| 9 | 8.561 | 3.13 | air |  |
| 10 | -217.35 | 0.6 | 1.804 / 46.5 | element 6 |
| 11 | 19.307 | 2.09 | air |  |
| 12 | -20.635 | 0.6 | 1.7725 / 49.6 | element 7 |
| 13 | -394.183 | 0.61 | air |  |
| 14 | 27.108 | 1.71 | 1.95906 / 17.5 | element 8 |
| 15 | -120.993 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 13.593 | 4.84 | 1.497 / 81.5 | element 9 |
| 18 | 60.413 | 4.79 | air |  |
| 19 | 11.131 | 5.11 | 1.497 / 81.5 | element 10, asphere |
| 20 | -77.966 | 1.3 | air | asphere |
| 21 | -27.087 | 0.7 | 1.83481 / 42.7 | element 11 |
| 22 | 12.82 | 0.58 | air |  |
| 23 | 19.758 | 0.6 | 1.804 / 46.5 | element 12 |
| 24 | 9.271 | 4.6 | 1.497 / 81.5 | element 13 |
| 25 | -22.94 | 4.65 | air |  |
| 26 | 20.225 | 3.45 | 1.497 / 81.5 | element 14 |
| 27 | -17.173 | d27 | air |  |
| 28 | 76.447 | 0.97 | 1.95906 / 17.5 | element 15 |
| 29 | -52.835 | 0.4 | 1.90525 / 35 | element 16 |
| 30 | 7.945 | d30 | air |  |
| 31 | 10.585 | 0.6 | 1.84666 / 23.8 | element 17 |
| 32 | 7.201 | 3.92 | 1.71999 / 50.2 | element 18 |
| 33 | -26.454 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -1.09202 | 8.62055E-05 | 5.68802E-07 | 3.66096E-09 |
| 20 | 0 | 1.71421E-04 | 6.36796E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.79 | mm | 0.0152 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.77 | mm | 0.0191 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 37.34 | mm | 0.149 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.77 | mm | 0.0191 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 100.1 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.77 | mm | 0.05 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
