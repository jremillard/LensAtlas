# Telephoto lens, 19 elements, 392.31 mm, f/4.1

- lens: US10241307B2/example-4
- source: US10241307B2
- example: Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.31
- f_number: 4.1
- half_field_deg: 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus including the same". It has 19 elements and one aspheric surface. The focal length is
392.31 mm at f/4.1, with a half field of 1.58 degrees.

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
- Half field: 1.585 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.744 | 13 | 1.48749 / 70.23 | element 1 |
| 2 | 3047.125 | 1 | air |  |
| 3 | 70.767 | 18 | 1.43875 / 94.66 | element 2 |
| 4 | 294.082 | 22.5 | air |  |
| 5 | 212.575 | 3.4 | 1.7725 / 49.6 | element 3 |
| 6 | 44.874 | 14.8 | 1.43875 / 94.66 | element 4 |
| 7 | 488.117 | 0.93 | air |  |
| 8 | 79.987 | 11.5 | 1.43875 / 94.66 | element 5 |
| 9 | -105.507 | 2.8 | 1.6968 / 55.53 | element 6 |
| 10 | 230.159 | 27.32 | air | asphere |
| 11 | -600.276 | 6 | 1.68893 / 31.07 | element 7 |
| 12 | -42.148 | 1.7 | 1.91082 / 35.25 | element 8 |
| 13 | -119.862 | 3 | air |  |
| 14 | infinity | 17 | air | stop |
| 15 | 208.62 | 2.1 | 1.8081 / 22.76 | element 9 |
| 16 | -130.039 | 0.85 | 1.83481 / 42.73 | element 10 |
| 17 | 37.158 | 29.11 | air |  |
| 18 | 33.257 | 1 | 1.92286 / 20.88 | element 11 |
| 19 | 26.59 | 5 | 1.48749 / 70.23 | element 12 |
| 20 | -125.168 | 3.6 | air |  |
| 21 | 110.766 | 3 | 1.8081 / 22.76 | element 13 |
| 22 | -45.578 | 0.9 | 1.734 / 51.47 | element 14 |
| 23 | 22.744 | 3.78 | air |  |
| 24 | -42.343 | 0.9 | 1.755 / 52.32 | element 15 |
| 25 | 57.537 | 3.3 | air |  |
| 26 | 65.519 | 6.7 | 1.72825 / 28.46 | element 16 |
| 27 | -29.177 | 2.2 | 1.92286 / 20.88 | element 17 |
| 28 | -84.818 | 0.2 | air |  |
| 29 | 52.681 | 7.5 | 1.738 / 32.26 | element 18 |
| 30 | -29.458 | 2.3 | 1.94595 / 17.98 | element 19 |
| 31 | -65.933 | 34.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.8701E-07 | -9.22454E-11 | -2.58615E-14 | -1.88249E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.31 | mm | 1.57 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
