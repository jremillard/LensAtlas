# Zoom lens, 21 elements, 4.82 to 144.54 mm, f/1.6 to 3.3

- lens: US10288856B2/example-2
- source: US10288856B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.82 to 144.54
- f_number: 1.6 to 3.3
- half_field_deg: 34.85 to 1.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 21 elements and 4 aspheric surfaces. The focal length is
4.82 to 144.54 mm at f/1.6 to 3.3, with a half field of 34.85 to 1.24 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d24 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 4.82 | 1.6 | 34.855 | 0.6 | 66.37 | 16.39 | 2.99 |
| 2 | 26.36 | 2.99 | 6.72 | 43.96 | 23.02 | 6.68 | 12.69 |
| 3 | 144.54 | 3.3 | 1.24 | 65.81 | 1.16 | 9.87 | 9.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 317.592 | 1.46 | 1.755 / 52.32 | element 1 |
| 2 | 69.935 | 12.23 | 1.43875 / 94.93 | element 2 |
| 3 | -219.017 | 0.1 | air |  |
| 4 | 81.779 | 1 | 1.64 / 60.08 | element 3 |
| 5 | 50.144 | 8.22 | 1.43875 / 94.93 | element 4 |
| 6 | 682.576 | 0.1 | air |  |
| 7 | 48.467 | 7.26 | 1.43875 / 94.93 | element 5 |
| 8 | 569.238 | d8 | air |  |
| 9 | -79.376 | 1 | 1.76802 / 49.24 | element 6, asphere |
| 10 | 10.133 | 6.4 | air | asphere |
| 11 | -12.465 | 0.5 | 1.497 / 81.54 | element 7 |
| 12 | 45.631 | 2.85 | 1.801 / 34.97 | element 8 |
| 13 | -27.254 | 0.1 | air |  |
| 14 | -29156753.884 | 0.5 | 1.43875 / 94.93 | element 9 |
| 15 | 15.53 | 2.38 | 1.64 / 60.08 | element 10 |
| 16 | 46.24 | d16 | air |  |
| 17 | infinity | 1.2 | air | stop |
| 18 | 17.709 | 4.36 | 1.497 / 81.54 | element 11, asphere |
| 19 | -154.026 | 0.7 | air | asphere |
| 20 | -93.211 | 0.7 | 1.6516 / 58.55 | element 12 |
| 21 | 28.527 | 5.3 | 1.43875 / 94.93 | element 13 |
| 22 | -20.759 | 0.76 | air |  |
| 23 | 56.517 | 0.6 | 1.64 / 60.08 | element 14 |
| 24 | 20.574 | d24 | air |  |
| 25 | 16.178 | 4.21 | 1.43875 / 94.93 | element 15 |
| 26 | -30.092 | 0.1 | air |  |
| 27 | 18.854 | 4.74 | 1.43875 / 94.93 | element 16 |
| 28 | -16.261 | 0.5 | 1.72916 / 54.68 | element 17 |
| 29 | 25.35 | d29 | air |  |
| 30 | -34.158 | 3 | 1.72916 / 54.68 | element 18 |
| 31 | -15.236 | 3 | 1.51633 / 64.14 | element 19 |
| 32 | -62.457 | 0.2 | air |  |
| 33 | 12.845 | 0.8 | 1.6779 / 55.34 | element 20 |
| 34 | 5.297 | 5.18 | 1.43875 / 94.93 | element 21 |
| 35 | 273.688 | 1.7 | air |  |
| 36 | infinity | 2.12 | 1.51633 / 64.14 |  |
| 37 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 6.42244E-05 | -2.72946E-07 | 5.7705E-10 | 0 |
| 10 | 0 | 3.80243E-06 | 0 | 0 | 0 |
| 18 | 0 | -7.57698E-06 | -2.29413E-08 | 3.73082E-10 | -1.5555E-12 |
| 19 | 0 | 4.70246E-05 | 2.21108E-08 | 4.01297E-10 | -1.0103E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.82 | mm | 0.0193 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.855 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 26.36 | mm | 0.105 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.72 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 144.54 | mm | 0.578 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.24 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
