# Wide-angle lens, 6 elements, 12.33 mm, f/3.6

- lens: US8755132B2/example-4
- source: US8755132B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.33
- f_number: 3.6
- half_field_deg: 45.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Imaging Corp. from the patent "Wide angle optical system and image
pickup apparatus using the same". It has 6 elements and 3 aspheric surfaces. The focal length is
12.33 mm at f/3.6, with a half field of 45.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.591 | 0.899 | 1.48749 / 70.23 | element 1 |
| 2 | 6.519 | 4.991 | air | asphere |
| 3 | 15.485 | 9.013 | 1.83481 / 42.71 | element 2 |
| 4 | -7.608 | 0.499 | 1.62588 / 35.7 | element 3 |
| 5 | -187.959 | 1.238 | air |  |
| 6 | infinity | 4.429 | air | stop |
| 7 | -8.539 | 0.754 | 1.75211 / 25.05 | element 4 |
| 8 | 20.227 | 2.288 | 1.72916 / 54.68 | element 5 |
| 9 | -35.708 | 0.15 | air |  |
| 10 | 34.528 | 4.653 | 1.85135 / 40.1 | element 6, asphere |
| 11 | -12.199 | 10.441 | air | asphere |
| 12 | infinity | 4.082 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.1296 | -1.0744E-04 | 1.5059E-06 | -3.9603E-08 |
| 10 | -30.8806 | 6.2454E-07 | 2.95E-07 | -5.0911E-10 |
| 11 | -3.974 | -1.5444E-04 | 1.4347E-06 | -1.9333E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.33 | mm | 0.0493 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
