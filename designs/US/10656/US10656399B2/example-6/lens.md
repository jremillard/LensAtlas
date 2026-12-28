# Zoom lens, 18 elements, 4.85 to 173.47 mm, f/1.69 to 3.94

- lens: US10656399B2/example-6
- source: US10656399B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 173.47
- f_number: 1.69 to 3.94
- half_field_deg: 33.12 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 18 elements and 5 aspheric surfaces. The focal length is
4.85 to 173.47 mm at f/1.69 to 3.94, with a half field of 33.12 to 1.02 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d17 | d25 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 1.69 | 33.115 | 0.6 | 48.3 | 19.9 | 6.62 |
| 2 | 28.43 | 2.98 | 6.19 | 32.84 | 16.06 | 8.14 | 18.39 |
| 3 | 173.47 | 3.94 | 1.025 | 47.23 | 1.67 | 18.37 | 8.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 385.818 | 1.46 | 1.788 / 47.37 | element 1 |
| 2 | 76.258 | 10.38 | 1.43875 / 94.93 | element 2 |
| 3 | -217.829 | 0.2 | air |  |
| 4 | 98.941 | 6.19 | 1.43875 / 94.93 | element 3 |
| 5 | -1648.864 | 0.1 | air |  |
| 6 | 69.961 | 1 | 1.6935 / 53.21 | element 4 |
| 7 | 44.871 | 7.07 | 1.43875 / 94.93 | element 5 |
| 8 | 221.583 | 0.1 | air |  |
| 9 | 38.722 | 5.64 | 1.43875 / 94.93 | element 6 |
| 10 | 177.036 | d10 | air |  |
| 11 | 378.469 | 1.1 | 1.7645 / 49.09 | element 7, asphere |
| 12 | 7.45 | 4.5 | air |  |
| 13 | -13.5 | 0.5 | 1.7725 / 49.6 | element 8 |
| 14 | 160.541 | 0.2 | air |  |
| 15 | 25.091 | 3 | 1.84666 / 23.78 | element 9 |
| 16 | -29.311 | 0.5 | 1.72916 / 54.68 | element 10 |
| 17 | -346.301 | d17 | air |  |
| 18 | 21.945 | 3.5 | 1.497 / 81.54 | element 11, asphere |
| 19 | -54.859 | 1 | air | asphere |
| 20 | infinity | 1 | air | stop |
| 21 | 387.318 | 0.7 | 1.90043 / 37.37 | element 12 |
| 22 | 91.656 | 3.5 | 1.497 / 81.61 | element 13 |
| 23 | -21.82 | 0.2 | air |  |
| 24 | 180.198 | 0.6 | 1.7725 / 49.6 | element 14 |
| 25 | 24.656 | d25 | air |  |
| 26 | 19.626 | 5.3 | 1.43875 / 94.93 | element 15, asphere |
| 27 | -17.321 | 0.6 | 1.84666 / 23.78 | element 16 |
| 28 | -22.368 | d28 | air |  |
| 29 | 37.289 | 0.7 | 1.883 / 40.76 | element 17, asphere |
| 30 | 8.661 | 3.39 | 1.53172 / 48.84 | element 18 |
| 31 | -25.317 | 5.05 | air |  |
| 32 | infinity | 2.1 | 1.51633 / 64.14 |  |
| 33 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 5.16202E-05 | -3.52156E-07 | 7.43368E-10 |
| 18 | 0 | -2.27726E-05 | 2.2558E-07 | 0 |
| 19 | 0 | 3.84649E-05 | 2.78712E-07 | 0 |
| 26 | 0 | -2.89721E-05 | 0 | 0 |
| 29 | 0 | -3.38952E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.115 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 28.43 | mm | 0.114 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.19 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 173.47 | mm | 0.694 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.025 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
