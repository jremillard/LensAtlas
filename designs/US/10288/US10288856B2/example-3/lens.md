# Zoom lens, 21 elements, 4.85 to 147.13 mm, f/1.78 to 4.09

- lens: US10288856B2/example-3
- source: US10288856B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 147.13
- f_number: 1.78 to 4.09
- half_field_deg: 33.51 to 1.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 21 elements and 3 aspheric surfaces. The focal length is
4.85 to 147.13 mm at f/1.78 to 4.09, with a half field of 33.51 to 1.21 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d17 | d25 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 1.78 | 33.51 | 0.6 | 58.57 | 20.91 | 6.02 |
| 2 | 28.43 | 3.01 | 6.155 | 39.69 | 19.48 | 8.59 | 18.34 |
| 3 | 147.13 | 4.09 | 1.205 | 56.35 | 2.82 | 13.19 | 13.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -409.623 | 1.46 | 1.6968 / 55.53 | element 1 |
| 2 | 94.731 | 11.53 | 1.43875 / 94.93 | element 2 |
| 3 | -118.168 | 0.1 | air |  |
| 4 | 231.902 | 1 | 1.72916 / 54.68 | element 3 |
| 5 | 67.028 | 10 | 1.43875 / 94.93 | element 4 |
| 6 | -258.268 | 1.95 | air |  |
| 7 | 59.126 | 6.91 | 1.43875 / 94.93 | element 5 |
| 8 | -2459.069 | 0.1 | air |  |
| 9 | 46.889 | 5.24 | 1.43875 / 94.93 | element 6 |
| 10 | 106.984 | d10 | air |  |
| 11 | 241.092 | 1 | 1.72903 / 54.04 | element 7, asphere |
| 12 | 8.321 | 5.25 | air |  |
| 13 | -12.183 | 0.52 | 1.43875 / 94.93 | element 8 |
| 14 | 15.095 | 3 | 1.801 / 34.97 | element 9 |
| 15 | -68.951 | 0.58 | air |  |
| 16 | -28.253 | 0.5 | 1.43875 / 94.93 | element 10 |
| 17 | -442.19 | d17 | air |  |
| 18 | infinity | 1.2 | air | stop |
| 19 | 18.785 | 5 | 1.497 / 81.54 | element 11, asphere |
| 20 | -51.419 | 0.2 | air | asphere |
| 21 | 225.849 | 0.7 | 1.64 / 60.08 | element 12 |
| 22 | 19.679 | 5.3 | 1.43875 / 94.93 | element 13 |
| 23 | -22.623 | 0.2 | air |  |
| 24 | -503.333 | 0.6 | 1.64 / 60.08 | element 14 |
| 25 | 25.661 | d25 | air |  |
| 26 | 31.363 | 2.8 | 1.43875 / 94.93 | element 15 |
| 27 | -56.351 | 0.53 | air |  |
| 28 | 27.965 | 4.2 | 1.43875 / 94.93 | element 16 |
| 29 | -95.094 | 0.6 | 1.85478 / 24.8 | element 17 |
| 30 | 560.167 | d30 | air |  |
| 31 | 38.513 | 0.7 | 1.64 / 60.08 | element 18 |
| 32 | 6.312 | 2.8 | 1.497 / 81.54 | element 19 |
| 33 | 66.295 | 0.2 | air |  |
| 34 | 16.138 | 1.81 | 1.64 / 60.08 | element 20 |
| 35 | 5.7 | 3.5 | 1.43875 / 94.93 | element 21 |
| 36 | -27.696 | 1.88 | air |  |
| 37 | infinity | 2.12 | 1.51633 / 64.14 |  |
| 38 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 4.62498E-05 | -2.53865E-07 | 2.41119E-10 |
| 19 | 0 | -1.53343E-05 | 8.35335E-08 | 0 |
| 20 | 0 | 4.45034E-05 | 9.69499E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.51 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 28.43 | mm | 0.114 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.155 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 147.13 | mm | 0.589 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.205 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
