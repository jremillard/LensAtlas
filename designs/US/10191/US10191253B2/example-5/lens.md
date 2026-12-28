# Camera lens, 13 elements, 17.27 mm, f/1.29

- lens: US10191253B2/example-5
- source: US10191253B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.27
- f_number: 1.29
- half_field_deg: 36.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPRATION from the patent "Single focus optical system and optical
apparatus using the same". It has 13 elements and 4 aspheric surfaces. The focal length is 17.27 mm
at f/1.29, with a half field of 36.33 degrees.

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
- Half field: 36.325 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 14.959 | 10.01 | air |  |
| 3 | 284.838 | 1.2 | 1.497 / 81.61 | element 2, asphere |
| 4 | 24.501 | 1.55 | air | asphere |
| 5 | 30.509 | 6.26 | 2.00069 / 25.46 | element 3 |
| 6 | -32.686 | 1.3 | 1.58144 / 40.75 | element 4 |
| 7 | 22.918 | 4.8 | air |  |
| 8 | -27.864 | 1.2 | 1.85478 / 24.8 | element 5 |
| 9 | 25.04 | 6.47 | 1.6968 / 55.53 | element 6 |
| 10 | -34.741 | 0.2 | air |  |
| 11 | 55.767 | 5.17 | 1.72916 / 54.68 | element 7 |
| 12 | -35.759 | 0.2 | air |  |
| 13 | 36.555 | 3.19 | 1.43875 / 94.93 | element 8 |
| 14 | 4229.057 | 0.62 | air |  |
| 15 | infinity | 3.41 | air | stop |
| 16 | 112.818 | 1.2 | 1.854 / 40.39 | element 9, asphere |
| 17 | 25.701 | 9.16 | air | asphere |
| 18 | 70.785 | 3.81 | 1.72916 / 54.68 | element 10 |
| 19 | -48.006 | 0.2 | air |  |
| 20 | 28.778 | 5.11 | 2.001 / 29.13 | element 11 |
| 21 | -53.599 | 1.2 | 1.85478 / 24.8 | element 12 |
| 22 | 18.702 | 1.95 | air |  |
| 23 | 38.612 | 2.63 | 1.72916 / 54.68 | element 13 |
| 24 | 13210.087 | 11.35 | air |  |
| 25 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.9827E-05 | -1.62289E-08 | -6.87416E-11 |
| 4 | 0 | -4.30732E-06 | -4.24639E-08 | -4.55491E-11 |
| 16 | 0 | -1.79188E-06 | 1.11638E-10 | 0 |
| 17 | 0 | 3.97297E-06 | -1.99307E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.27 | mm | 0.0691 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.325 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
