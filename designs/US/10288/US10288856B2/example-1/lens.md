# Zoom lens, 22 elements, 4.85 to 174.57 mm, f/1.69 to 3.96

- lens: US10288856B2/example-1
- source: US10288856B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 174.57
- f_number: 1.69 to 3.96
- half_field_deg: 33.24 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 22 elements and 3 aspheric surfaces. The focal length is
4.85 to 174.57 mm at f/1.69 to 3.96, with a half field of 33.24 to 1.02 degrees. The table gives 3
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
| 1 | 4.85 | 1.69 | 33.24 | 0.6 | 56.92 | 19.19 | 5.71 |
| 2 | 28.43 | 3.06 | 6.155 | 38.33 | 19.2 | 7.58 | 17.33 |
| 3 | 174.57 | 3.96 | 1.02 | 55.57 | 1.95 | 20.6 | 4.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 431.364 | 1.46 | 1.755 / 52.32 | element 1 |
| 2 | 68.349 | 11.19 | 1.43875 / 94.93 | element 2 |
| 3 | -235.369 | 0.1 | air |  |
| 4 | 208.117 | 1 | 1.64 / 60.08 | element 3 |
| 5 | 60.516 | 9.9 | 1.43875 / 94.93 | element 4 |
| 6 | -1774.661 | 1.74 | air |  |
| 7 | 61.514 | 7.32 | 1.43875 / 94.93 | element 5 |
| 8 | -415.961 | 0.1 | air |  |
| 9 | 48.375 | 5.46 | 1.43875 / 94.93 | element 6 |
| 10 | 156.024 | d10 | air |  |
| 11 | 69.391 | 1 | 1.76802 / 49.24 | element 7, asphere |
| 12 | 7.765 | 5.32 | air |  |
| 13 | -11.8 | 0.52 | 1.497 / 81.54 | element 8 |
| 14 | 14.208 | 3 | 1.801 / 34.97 | element 9 |
| 15 | -122.65 | 1.44 | air |  |
| 16 | -15.435 | 0.5 | 1.43875 / 94.93 | element 10 |
| 17 | 2706.128 | 2.22 | 1.64 / 60.08 | element 11 |
| 18 | -25.283 | d18 | air |  |
| 19 | infinity | 1.2 | air | stop |
| 20 | 20.312 | 5 | 1.497 / 81.54 | element 12, asphere |
| 21 | -46.806 | 0.2 | air | asphere |
| 22 | 681.141 | 0.7 | 1.6516 / 58.55 | element 13 |
| 23 | 23.127 | 5.3 | 1.43875 / 94.93 | element 14 |
| 24 | -23.107 | 0.76 | air |  |
| 25 | 449.302 | 0.6 | 1.64 / 60.08 | element 15 |
| 26 | 23.277 | d26 | air |  |
| 27 | 20.251 | 3.2 | 1.43875 / 94.93 | element 16 |
| 28 | -28.599 | 0.5 | air |  |
| 29 | 27.386 | 3.2 | 1.43875 / 94.93 | element 17 |
| 30 | -21.7 | 0.6 | 1.72916 / 54.68 | element 18 |
| 31 | 55 | d31 | air |  |
| 32 | 48.3 | 0.6 | 1.72916 / 54.68 | element 19 |
| 33 | 7.536 | 3 | 1.51633 / 64.14 | element 20 |
| 34 | -53.038 | 0.68 | air |  |
| 35 | 17.032 | 0.8 | 1.6779 / 55.34 | element 21 |
| 36 | 7.5 | 2.5 | 1.43875 / 94.93 | element 22 |
| 37 | -103.416 | 3.91 | air |  |
| 38 | infinity | 2.12 | 1.51633 / 64.14 |  |
| 39 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 5.08948E-05 | -2.94765E-07 | 2.36268E-10 |
| 20 | 0 | -1.81866E-05 | 6.29863E-08 | 0 |
| 21 | 0 | 3.83811E-05 | 7.18566E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.24 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 28.43 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.155 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 174.57 | mm | 0.698 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.02 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
