# Zoom lens, 14 elements, 18.55 to 28.72 mm, f/1.85 to 2.58

- lens: US8068289B2/example-2
- source: US8068289B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.55 to 28.72
- f_number: 1.85 to 2.58
- half_field_deg: 33.3 to 23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 14 elements and 2 aspheric surfaces. The focal length is 18.55 to 28.72 mm at
f/1.85 to 2.58, with a half field of 33.3 to 23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d20 | d25 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.55 | 1.85 | 33.3 | 31.21 | 34.72 | 1.32 | 8.22 | 0.98 | 0.270636 |
| 2 | 21.89 | 2.12 | 29.1 | 23.36 | 29.47 | 6.49 | 10.63 | 6.5 | 0.271192 |
| 3 | 28.72 | 2.58 | 23 | 13.36 | 21.06 | 18.24 | 8.66 | 15.13 | 0.270851 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.047 | 2.2 | 1.6968 / 55.5 | element 1 |
| 2 | 22.951 | 6.56 | air |  |
| 3 | 47.989 | 1.75 | 1.6968 / 55.5 | element 2 |
| 4 | 28.366 | 7.26 | air |  |
| 5 | -260.952 | 1.8 | 1.65844 / 50.9 | element 3 |
| 6 | 81.83 | 2.32 | air |  |
| 7 | 1364.532 | 3.6 | 1.52996 / 55.8 | element 4, asphere |
| 8 | 487.85 | d8 | air | asphere |
| 9 | 427.062 | 5.95 | 1.54814 / 45.8 | element 5 |
| 10 | -42.601 | 0 | air |  |
| 11 | infinity | 0.16 | air |  |
| 12 | 75.136 | 3.37 | 1.6727 / 32.1 | element 6 |
| 13 | -424.14 | 2.21 | air |  |
| 14 | -55.409 | 2.2 | 1.65844 / 50.9 | element 7 |
| 15 | -195.296 | d15 | air |  |
| 16 | infinity | 0.44 | air | stop |
| 17 | 91.299 | 2.57 | 1.56384 / 60.7 | element 8 |
| 18 | -70.556 | d18 | air |  |
| 19 | 37.311 | 1 | 1.72342 / 38 | element 9 |
| 20 | 23.865 | d20 | air |  |
| 21 | -21.157 | 1.35 | 1.84666 / 23.8 | element 10 |
| 22 | 118.635 | 8.16 | 1.497 / 81.5 | element 11 |
| 23 | -24.42 | 0.15 | air |  |
| 24 | 173.326 | 7 | 1.497 / 81.5 | element 12 |
| 25 | -33.892 | d25 | air |  |
| 26 | 69.897 | 5.5 | 1.77071 / 23 | element 13 |
| 27 | -66.419 | 1.5 | air |  |
| 28 | -67.804 | 1.5 | 1.84666 / 23.8 | element 14 |
| 29 | -358.601 | 5.93 | air |  |
| 30 | infinity | 30.3 | 1.51633 / 64.1 |  |
| 31 | infinity | 0 | air |  |
| 32 | infinity | 21 | 1.6968 / 55.5 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 4924.37 | 1.9938E-05 | -4.45209E-08 | 9.43125E-11 | -1.77451E-13 | 0 |
| 8 | 0 | 1.2188E-05 | -3.59094E-08 | 3.9158E-11 | -6.24508E-14 | -7.73723E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.55 | mm | 0.0742 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 21.89 | mm | 0.0876 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 28.72 | mm | 0.115 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
