# Zoom lens, 21 elements, 4.85 to 163.61 mm, f/1.8 to 4.06

- lens: US10288856B2/example-4
- source: US10288856B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 163.61
- f_number: 1.8 to 4.06
- half_field_deg: 33.41 to 1.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 21 elements and 3 aspheric surfaces. The focal length is
4.85 to 163.61 mm at f/1.8 to 4.06, with a half field of 33.41 to 1.08 degrees. The table gives 3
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
| 1 | 4.85 | 1.8 | 33.41 | 0.6 | 58.83 | 20.9 | 6.16 |
| 2 | 28.42 | 3.02 | 6.155 | 39.71 | 19.72 | 8.43 | 18.64 |
| 3 | 163.61 | 4.06 | 1.085 | 56.99 | 2.45 | 16.99 | 10.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -412.287 | 1.46 | 1.6968 / 55.53 | element 1 |
| 2 | 96.578 | 11.13 | 1.43875 / 94.93 | element 2 |
| 3 | -118.104 | 0.1 | air |  |
| 4 | 216.765 | 1 | 1.72916 / 54.68 | element 3 |
| 5 | 66.024 | 10 | 1.43875 / 94.93 | element 4 |
| 6 | -279.727 | 2.24 | air |  |
| 7 | 59.267 | 6.81 | 1.43875 / 94.93 | element 5 |
| 8 | -79322.928 | 0.1 | air |  |
| 9 | 46.636 | 5.24 | 1.43875 / 94.93 | element 6 |
| 10 | 111.302 | d10 | air |  |
| 11 | 178.922 | 1 | 1.72903 / 54.04 | element 7, asphere |
| 12 | 7.911 | 5.25 | air |  |
| 13 | -11.247 | 0.52 | 1.43875 / 94.93 | element 8 |
| 14 | 22.453 | 0.2 | air |  |
| 15 | 18.603 | 3 | 1.801 / 34.97 | element 9 |
| 16 | -47.413 | 0.5 | 1.43875 / 94.93 | element 10 |
| 17 | 69.982 | d17 | air |  |
| 18 | infinity | 1.2 | air | stop |
| 19 | 19.166 | 5 | 1.497 / 81.54 | element 11, asphere |
| 20 | -49.492 | 0.2 | air | asphere |
| 21 | 166.418 | 0.7 | 1.64 / 60.08 | element 12 |
| 22 | 19.364 | 5.3 | 1.43875 / 94.93 | element 13 |
| 23 | -22.7 | 0.2 | air |  |
| 24 | -239.609 | 0.6 | 1.64 / 60.08 | element 14 |
| 25 | 26.204 | d25 | air |  |
| 26 | 30.806 | 2.8 | 1.43875 / 94.93 | element 15 |
| 27 | -60.03 | 0.93 | air |  |
| 28 | 34.012 | 4.2 | 1.43875 / 94.93 | element 16 |
| 29 | -56.931 | 0.6 | 1.85478 / 24.8 | element 17 |
| 30 | -190.812 | d30 | air |  |
| 31 | 26.599 | 0.7 | 1.64 / 60.08 | element 18 |
| 32 | 6.124 | 2.8 | 1.497 / 81.54 | element 19 |
| 33 | 38.579 | 0.2 | air |  |
| 34 | 16.596 | 1.81 | 1.64 / 60.08 | element 20 |
| 35 | 5.7 | 3.5 | 1.43875 / 94.93 | element 21 |
| 36 | -28.707 | 1.65 | air |  |
| 37 | infinity | 2.12 | 1.51633 / 64.14 |  |
| 38 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 5.50266E-05 | -3.22177E-07 | 1.92464E-10 |
| 19 | 0 | -1.35679E-05 | 8.98349E-08 | 0 |
| 20 | 0 | 4.54909E-05 | 9.90974E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.41 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 28.42 | mm | 0.114 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.155 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 163.61 | mm | 0.654 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.085 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
