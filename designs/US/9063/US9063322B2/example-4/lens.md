# Zoom lens, 12 elements, 5.7 to 57 mm, f/3.14 to 5.95

- lens: US9063322B2/example-4
- source: US9063322B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.7 to 57
- f_number: 3.14 to 5.95
- half_field_deg: 35.1 to 4.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 12
elements and 4 aspheric surfaces. The focal length is 5.7 to 57 mm at f/3.14 to 5.95, with a half
field of 35.1 to 4.01 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.7 | 3.14 | 35.1 | 1 | 14.051 | 2.858 | 1 |
| 2 | 18.025 | 4.57 | 12.5 | 9.483 | 7.069 | 3.243 | 5.791 |
| 3 | 57 | 5.95 | 4.01 | 17.19 | 0.8 | 5.645 | 5.967 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.028405 | 1 | 2.00069 / 25.46 | element 1 |
| 2 | 33.121364 | 3.5 | 1.5924 / 68.4 | element 2 |
| 3 | -62.361005 | 0.1 | air |  |
| 4 | 20.07157 | 2.5 | 1.5924 / 68.4 | element 3 |
| 5 | 59.34882 | d5 | air |  |
| 6 | -75.253036 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 6.680597 | 2.071 | air |  |
| 8 | -25.061533 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 6.06133 | 2.2 | 1.84666 / 23.78 | element 6 |
| 10 | -56.426907 | d10 | air |  |
| 11 | 5.861177 | 2.2 | 1.5168 / 64.2 | element 7 |
| 12 | -9.626489 | 0.6 | 2.00069 / 25.46 | element 8 |
| 13 | -28.796869 | 0.2 | air |  |
| 14 | 20.860609 | 1 | 1.50957 / 56.36 | element 9, asphere |
| 15 | -12.991012 | 1.883 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 19.664396 | 1.6 | 1.50957 / 56.36 | element 10, asphere |
| 18 | -6.743663 | 0.4 | air | asphere |
| 19 | -3.569211 | 0.6 | 1.883 / 40.8 | element 11 |
| 20 | 6.06959 | 1.6 | 1.59551 / 39.22 | element 12 |
| 21 | -8.822736 | d21 | air |  |
| 22 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 23 | infinity | 2.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -2.7283E-03 | -1.3714E-04 | 1.0859E-06 | -6.7908E-07 |
| 15 | 0 | -2.1122E-03 | -9.7241E-05 | 1.5598E-06 | -4.9997E-07 |
| 17 | 0 | -2.7233E-03 | -2.7323E-04 | 1.3839E-04 | -2.7859E-05 |
| 18 | 0 | -5.7286E-03 | -4.1494E-04 | 1.8439E-04 | -3.6551E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.7 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 18.025 | mm | 0.0721 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 57 | mm | 0.228 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
