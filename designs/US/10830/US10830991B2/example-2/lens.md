# Camera lens, 14 elements, 12.33 mm, f/1.43

- lens: US10830991B2/example-2
- source: US10830991B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.33
- f_number: 1.43
- half_field_deg: 44.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single-focus optical system and optical
apparatus using the same". It has 14 elements and 5 aspheric surfaces. The focal length is 12.33 mm
at f/1.43, with a half field of 44.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.359 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17.447 | 4 | air |  |
| 3 | 28 | 1.05 | 1.497 / 81.61 | element 2, asphere |
| 4 | 10.998 | 12.21 | air | asphere |
| 5 | -23.269 | 2.78 | 1.804 / 46.57 | element 3 |
| 6 | -263.331 | 7 | 1.84666 / 23.78 | element 4 |
| 7 | -48.151 | 2.94 | air |  |
| 8 | 34.802 | 4.7 | 1.6968 / 55.53 | element 5 |
| 9 | -69.074 | 4.34 | air |  |
| 10 | -29.726 | 1 | 1.69895 / 30.13 | element 6 |
| 11 | 24.142 | 5.42 | 1.43875 / 94.93 | element 7 |
| 12 | -69.211 | 0.4 | air |  |
| 13 | 43.592 | 5.43 | 1.80518 / 25.42 | element 8 |
| 14 | -66.668 | 1.2 | air |  |
| 15 | infinity | 1.2 | air | stop |
| 16 | 23.844 | 6.23 | 1.497 / 81.61 | element 9, asphere |
| 17 | -40.207 | 0.4 | air | asphere |
| 18 | 128.972 | 3.47 | 1.43875 / 94.93 | element 10 |
| 19 | -28.86 | 1.5 | 1.64769 / 33.79 | element 11 |
| 20 | 22.338 | 6.68 | air |  |
| 21 | -25.599 | 1.5 | 1.88202 / 37.22 | element 12 |
| 22 | -35.024 | 0.74 | air | asphere |
| 23 | 40.421 | 6.59 | 1.43875 / 94.93 | element 13 |
| 24 | -15.529 | 2.1 | air |  |
| 25 | -22.517 | 2 | 2.00069 / 25.46 | element 14 |
| 26 | -25.897 | 10.75 | air |  |
| 27 | infinity | 4 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.97524E-05 | -6.94238E-08 | 3.0228E-10 |
| 4 | -0.346 | 2.695E-06 | -1.37276E-07 | -9.7137E-11 |
| 16 | 0 | -4.2354E-06 | -1.84329E-09 | -1.18407E-10 |
| 17 | 0 | 1.83935E-05 | -6.52797E-08 | 1.06552E-10 |
| 22 | 0 | 4.6877E-05 | 1.64627E-07 | 6.00709E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.33 | mm | 0.0493 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.45 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
