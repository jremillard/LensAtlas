# Telephoto lens, 19 elements, 392.27 mm, f/4.09

- lens: US10241307B2/example-5
- source: US10241307B2
- example: Example 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.27
- f_number: 4.09
- half_field_deg: 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus including the same". It has 19 elements and one aspheric surface. The focal length is
392.27 mm at f/4.09, with a half field of 1.58 degrees.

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
| 1 | 176.41 | 11.8 | 1.48749 / 70.23 | element 1 |
| 2 | 7536.733 | 56.55 | air |  |
| 3 | 73.129 | 12.8 | 1.43875 / 94.66 | element 2 |
| 4 | 259.055 | 22.5 | air |  |
| 5 | 183.06 | 3.8 | 1.804 / 46.58 | element 3 |
| 6 | 48.554 | 11 | 1.43875 / 94.66 | element 4 |
| 7 | 215.281 | 1.77 | air |  |
| 8 | 81.117 | 12.2 | 1.43875 / 94.66 | element 5 |
| 9 | -78.333 | 3 | 1.6968 / 55.53 | element 6 |
| 10 | -2742.043 | 24.05 | air | asphere |
| 11 | 19969.113 | 8 | 1.71736 / 29.52 | element 7 |
| 12 | -41.541 | 2.7 | 1.90366 / 31.32 | element 8 |
| 13 | -123.414 | 3.01 | air |  |
| 14 | infinity | 19 | air | stop |
| 15 | 242.169 | 2.1 | 1.8081 / 22.76 | element 9 |
| 16 | -188.776 | 0.85 | 1.804 / 46.58 | element 10 |
| 17 | 35.654 | 27.73 | air |  |
| 18 | 33.489 | 1 | 1.92286 / 20.88 | element 11 |
| 19 | 26.971 | 5 | 1.48749 / 70.23 | element 12 |
| 20 | -129.495 | 3.6 | air |  |
| 21 | 171.575 | 3 | 1.8081 / 22.76 | element 13 |
| 22 | -47.173 | 0.9 | 1.6968 / 55.53 | element 14 |
| 23 | 21.371 | 4.15 | air |  |
| 24 | -37.614 | 0.95 | 1.6968 / 55.53 | element 15 |
| 25 | 100.74 | 3.45 | air |  |
| 26 | 46.849 | 8 | 1.738 / 32.26 | element 16 |
| 27 | -35.843 | 2.5 | 1.92286 / 20.88 | element 17 |
| 28 | -77.161 | 0.2 | air |  |
| 29 | 71.26 | 7.5 | 1.738 / 32.26 | element 18 |
| 30 | -29.082 | 2.3 | 1.92286 / 20.88 | element 19 |
| 31 | -110.729 | 33.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -2.8159E-07 | -1.14446E-10 | -1.72838E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.27 | mm | 1.57 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
