# Zoom lens, 10 elements, 6.65 to 14.63 mm, f/3.49 to 4.9

- lens: US8665530B2/example-2
- source: US8665530B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.65 to 14.63
- f_number: 3.49 to 4.9
- half_field_deg: 31.54 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 6 aspheric surfaces. The focal length is 6.65 to 14.63 mm at f/3.49 to
4.9, with a half field of 31.54 to 14.4 degrees. The table gives 5 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d19 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.65 | 3.49 | 31.54 | 0.4 | 5.59 | 4.31 | 4.03 | 2.18 | 1.041488 |
| 2 | 11.25 | 4.44 | 18.63 | 2.64 | 3.35 | 2.08 | 3.68 | 4.76 | 0.993652 |
| 3 | 19.02 | 4.95 | 11.025 | 5.59 | 0.4 | 1 | 3.8 | 5.72 | 0.979739 |
| 4 | 8.65 | 3.94 | 24.1 | 1.53 | 4.45 | 3.21 | 3.78 | 3.53 | 1.030164 |
| 5 | 14.63 | 4.9 | 14.4 | 3.84 | 2.14 | 1.12 | 3.73 | 5.68 | 0.978286 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 103.342 | 0.7 | 1.92286 / 18.9 | element 1 |
| 3 | 10.488 | 1.2 | air |  |
| 4 | infinity | 7.3 | 1.84666 / 23.78 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 13.136 | 1.61 | 1.8061 / 40.88 | element 2, asphere |
| 7 | -17.578 | d7 | air |  |
| 8 | -22.899 | 0.5 | 1.883 / 40.76 | element 3 |
| 9 | 16.472 | 0.45 | air |  |
| 10 | -25.339 | 0.5 | 1.788 / 47.37 | element 4 |
| 11 | 8.666 | 1.11 | 1.92286 / 18.9 | element 5 |
| 12 | 29.546 | d12 | air |  |
| 13 | 14.923 | 0.85 | 1.53071 / 55.69 | element 6, asphere |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 4.4 | 2.58 | 1.497 / 81.54 | element 7, asphere |
| 17 | -8.027 | 0.68 | air | asphere |
| 18 | 6.921 | 0.78 | 1.84666 / 23.78 | element 8 |
| 19 | 3.449 | d19 | air |  |
| 20 | -20 | 0.6 | 1.63493 / 23.9 | element 9, asphere |
| 21 | 14.353 | d21 | air |  |
| 22 | 49.709 | 1.84 | 1.53071 / 55.69 | element 10 |
| 23 | -11 | 0 | air | asphere |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -2.954 | 5.02895E-05 | -1.18713E-06 | 0 |
| 13 | -1.969 | 1.04106E-04 | -1.38113E-05 | 0 |
| 16 | -2.313 | 1.74342E-03 | -4.00607E-05 | 0 |
| 17 | 0.413 | 1.62982E-03 | -3.1642E-05 | 0 |
| 20 | 5 | -8.14081E-05 | -1.2785E-04 | 0 |
| 23 | 4.067 | 2.12756E-03 | -1.34525E-04 | 3.63385E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.65 | mm | 0.0266 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.25 | mm | 0.045 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 19.02 | mm | 0.0761 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 8.65 | mm | 0.0346 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 14.63 | mm | 0.0585 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
