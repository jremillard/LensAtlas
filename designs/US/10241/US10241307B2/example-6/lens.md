# Telephoto lens, 19 elements, 394.97 mm, f/4.15

- lens: US10241307B2/example-6
- source: US10241307B2
- example: Example 6, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 394.97
- f_number: 4.15
- half_field_deg: 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus including the same". It has 19 elements and 2 aspheric surfaces. The focal length is
394.97 mm at f/4.15, with a half field of 1.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.991 | 13 | 1.48749 / 70.23 | element 1 |
| 2 | 9000 | 1.39 | air |  |
| 3 | 65.865 | 19.4 | 1.43875 / 94.66 | element 2 |
| 4 | 419.394 | 16.3 | air | asphere |
| 5 | 172.634 | 3.4 | 1.757 / 47.82 | element 3 |
| 6 | 43.573 | 15 | 1.43875 / 94.66 | element 4 |
| 7 | 270.883 | 1.76 | air | asphere |
| 8 | 58.037 | 11 | 1.43875 / 94.66 | element 5 |
| 9 | 250.512 | 3 | 1.6968 / 55.53 | element 6 |
| 10 | 66.882 | 21.4 | air |  |
| 11 | 291.719 | 8 | 1.74077 / 27.79 | element 7 |
| 12 | -49.999 | 1.7 | 1.90366 / 31.32 | element 8 |
| 13 | -544.576 | 8.37 | air |  |
| 14 | infinity | 17 | air | stop |
| 15 | 229.161 | 2.1 | 1.8081 / 22.76 | element 9 |
| 16 | -88.588 | 0.85 | 1.83481 / 42.73 | element 10 |
| 17 | 38.358 | 30.38 | air |  |
| 18 | 30.771 | 1 | 1.92286 / 20.88 | element 11 |
| 19 | 23.463 | 5 | 1.48749 / 70.23 | element 12 |
| 20 | -115.701 | 3.6 | air |  |
| 21 | 204.342 | 3 | 1.8081 / 22.76 | element 13 |
| 22 | -38.091 | 0.9 | 1.734 / 51.47 | element 14 |
| 23 | 23.848 | 3.82 | air |  |
| 24 | -49.321 | 0.9 | 1.755 / 52.32 | element 15 |
| 25 | 62.836 | 3.3 | air |  |
| 26 | 53.599 | 7.08 | 1.69895 / 30.13 | element 16 |
| 27 | -33.176 | 2.2 | 1.92286 / 20.88 | element 17 |
| 28 | -77.635 | 0.2 | air |  |
| 29 | 57.993 | 8.2 | 1.738 / 32.26 | element 18 |
| 30 | -32.242 | 2.3 | 1.94595 / 17.98 | element 19 |
| 31 | -83.902 | 38.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 9.6119E-08 | -5.5123E-12 | 2.6701E-16 | 1.0015E-20 |
| 7 | 0 | 1.2562E-11 | -9.9E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 394.97 | mm | 1.58 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
