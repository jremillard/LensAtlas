# Telephoto lens, 19 elements, 391.7 mm, f/4.08

- lens: US10241307B2/example-1
- source: US10241307B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 391.7
- f_number: 4.08
- half_field_deg: 1.59
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus including the same". It has 19 elements and one aspheric surface. The focal length is
391.7 mm at f/4.08, with a half field of 1.59 degrees.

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
- Half field: 1.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 222.316 | 7.6 | 1.48749 / 70.23 | element 1 |
| 2 | -16370 | 25 | air |  |
| 3 | 71.637 | 14.7 | 1.43875 / 94.66 | element 2 |
| 4 | 436.801 | 31.26 | air | asphere |
| 5 | 218.528 | 2 | 1.804 / 46.58 | element 3 |
| 6 | 49.276 | 13.2 | 1.43875 / 94.66 | element 4 |
| 7 | -374.781 | 0.3 | air |  |
| 8 | 63.635 | 8 | 1.43875 / 94.66 | element 5 |
| 9 | -5376.103 | 1.6 | 1.6968 / 55.53 | element 6 |
| 10 | 91.169 | 18.78 | air |  |
| 11 | -566.763 | 7.5 | 1.71736 / 29.52 | element 7 |
| 12 | -56.933 | 2.5 | 1.91082 / 35.25 | element 8 |
| 13 | -156.201 | 10 | air |  |
| 14 | infinity | 19 | air | stop |
| 15 | 210.469 | 2.1 | 1.8081 / 22.76 | element 9 |
| 16 | -148.471 | 0.85 | 1.83481 / 42.73 | element 10 |
| 17 | 36.03 | 28.55 | air |  |
| 18 | 34.126 | 1 | 1.92286 / 20.88 | element 11 |
| 19 | 26.773 | 5 | 1.48749 / 70.23 | element 12 |
| 20 | -111.158 | 3.6 | air |  |
| 21 | 176.785 | 3 | 1.8081 / 22.76 | element 13 |
| 22 | -48.156 | 0.9 | 1.6968 / 55.53 | element 14 |
| 23 | 21.802 | 4.16 | air |  |
| 24 | -37.048 | 0.9 | 1.6968 / 55.53 | element 15 |
| 25 | 82.86 | 3.3 | air |  |
| 26 | 48.468 | 6.7 | 1.6727 / 32.1 | element 16 |
| 27 | -31.215 | 2.5 | 1.92286 / 20.88 | element 17 |
| 28 | -64.693 | 0.2 | air |  |
| 29 | 63.261 | 8.78 | 1.738 / 32.26 | element 18 |
| 30 | -28.147 | 2 | 1.92286 / 20.88 | element 19 |
| 31 | -82.497 | 34.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 9.07E-08 | -3.01E-12 | 9.1005E-17 | 1E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 391.7 | mm | 1.57 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
