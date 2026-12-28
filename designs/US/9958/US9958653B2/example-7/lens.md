# Camera lens, 12 elements, 17.53 mm, f/1.29

- lens: US9958653B2/example-7
- source: US9958653B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.53
- f_number: 1.29
- half_field_deg: 35.24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 17.53 mm at
f/1.29, with a half field of 35.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.245 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5148.256 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 18.807 | 6.39 | air | asphere |
| 3 | 42.326 | 3.23 | 1.84666 / 23.78 | element 2 |
| 4 | 346.117 | 0.4 | air |  |
| 5 | 24.689 | 3.11 | 2.001 / 29.13 | element 3 |
| 6 | 55.765 | 1 | 1.6668 / 33.05 | element 4 |
| 7 | 14.112 | 8.98 | air |  |
| 8 | -15.886 | 1.2 | 1.69895 / 30.13 | element 5 |
| 9 | 31.567 | 7.04 | 1.497 / 81.61 | element 6 |
| 10 | -20.543 | 1.4 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 87.111 | 5.41 | 2.001 / 29.13 | element 7 |
| 13 | -35.861 | 0.4 | air |  |
| 14 | 35.014 | 6.91 | 1.64 / 60.08 | element 8 |
| 15 | -28.217 | 1.2 | 1.84666 / 23.78 | element 9 |
| 16 | 127.412 | 2.1 | air |  |
| 17 | 61.8 | 1.2 | 1.6968 / 55.53 | element 10, asphere |
| 18 | 22.454 | 7.85 | air | asphere |
| 19 | 41.243 | 6.36 | 1.497 / 81.61 | element 11 |
| 20 | -18.974 | 0.4 | air | asphere |
| 21 | 27.365 | 2 | 1.84666 / 23.78 | element 12 |
| 22 | 22.95 | 13.74 | air |  |
| 23 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -7.77095E-06 | -3.61202E-08 | 8.79759E-11 | -5.37766E-13 |
| 17 | 0 | 7.47784E-06 | -1.60739E-07 | 3.61719E-10 | 0 |
| 18 | 0 | 2.12764E-05 | -1.70569E-07 | 1.89648E-10 | 4.41707E-13 |
| 20 | 0 | 3.68441E-05 | -4.88703E-08 | 2.31428E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.53 | mm | 0.0701 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.245 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
