# Zoom lens, 22 elements, 4.85 to 174.58 mm, f/1.76 to 3.9

- lens: US10288856B2/example-6
- source: US10288856B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 174.58
- f_number: 1.76 to 3.9
- half_field_deg: 33.36 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 22 elements and 3 aspheric surfaces. The focal length is
4.85 to 174.58 mm at f/1.76 to 3.9, with a half field of 33.36 to 1.02 degrees. The table gives 3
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
| 1 | 4.85 | 1.76 | 33.36 | 0.6 | 59.56 | 16.71 | 4.52 |
| 2 | 28.43 | 3.22 | 6.215 | 37.2 | 18.71 | 8.68 | 16.79 |
| 3 | 174.58 | 3.9 | 1.025 | 54.82 | 1.95 | 19.93 | 4.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 761.763 | 1.46 | 1.755 / 52.32 | element 1 |
| 2 | 72.038 | 10.97 | 1.43875 / 94.93 | element 2 |
| 3 | -215.403 | 0.1 | air |  |
| 4 | 142.899 | 1 | 1.64 / 60.08 | element 3 |
| 5 | 55.732 | 9.9 | 1.43875 / 94.93 | element 4 |
| 6 | 1313.534 | 0.37 | air |  |
| 7 | 59.296 | 7.56 | 1.43875 / 94.93 | element 5 |
| 8 | -678.534 | 0.1 | air |  |
| 9 | 48.781 | 5.53 | 1.43875 / 94.93 | element 6 |
| 10 | 160.099 | d10 | air |  |
| 11 | 57.257 | 1 | 1.76802 / 49.24 | element 7, asphere |
| 12 | 7.632 | 5.45 | air |  |
| 13 | -11.8 | 0.52 | 1.497 / 81.54 | element 8 |
| 14 | 13.743 | 3 | 1.801 / 34.97 | element 9 |
| 15 | -212.524 | 1.7 | air |  |
| 16 | -13.906 | 0.5 | 1.43875 / 94.93 | element 10 |
| 17 | -96.565 | 3.22 | 1.64 / 60.08 | element 11 |
| 18 | -21.289 | d18 | air |  |
| 19 | infinity | 1.2 | air | stop |
| 20 | 19.635 | 5 | 1.497 / 81.54 | element 12, asphere |
| 21 | -36.958 | 0.2 | air | asphere |
| 22 | 1489.642 | 0.7 | 1.6516 / 58.55 | element 13 |
| 23 | 19.461 | 5.3 | 1.43875 / 94.93 | element 14 |
| 24 | -23.588 | 1.54 | air |  |
| 25 | -97.248 | 0.6 | 1.64 / 60.08 | element 15 |
| 26 | 32.827 | d26 | air |  |
| 27 | 24.918 | 3.2 | 1.43875 / 94.93 | element 16 |
| 28 | -26.336 | 0.5 | air |  |
| 29 | 25.009 | 3.2 | 1.43875 / 94.93 | element 17 |
| 30 | -21.7 | 0.6 | 1.72916 / 54.68 | element 18 |
| 31 | 55 | d31 | air |  |
| 32 | 56.731 | 0.6 | 1.72916 / 54.68 | element 19 |
| 33 | 7.785 | 3 | 1.51633 / 64.14 | element 20 |
| 34 | -79.881 | 2.61 | air |  |
| 35 | 16 | 0.8 | 1.6779 / 55.34 | element 21 |
| 36 | 7.84 | 2.5 | 1.43875 / 94.93 | element 22 |
| 37 | -63.424 | 2.14 | air |  |
| 38 | infinity | 2.12 | 1.51633 / 64.14 |  |
| 39 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 4.91439E-05 | -2.33489E-07 | -1.93507E-10 |
| 20 | 0 | -2.01479E-05 | 4.07274E-08 | 0 |
| 21 | 0 | 3.67763E-05 | 3.98627E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.36 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 28.43 | mm | 0.114 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.215 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 174.58 | mm | 0.698 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.025 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
