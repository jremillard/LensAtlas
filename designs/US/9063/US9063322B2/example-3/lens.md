# Zoom lens, 11 elements, 5.593 to 55.932 mm, f/3.08 to 5.84

- lens: US9063322B2/example-3
- source: US9063322B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.593 to 55.932
- f_number: 3.08 to 5.84
- half_field_deg: 35.6 to 4.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 11
elements and 3 aspheric surfaces. The focal length is 5.593 to 55.932 mm at f/3.08 to 5.84, with a
half field of 35.6 to 4.09 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.593 | 3.08 | 35.6 | 1 | 14.597 | 3.12 | 1.092 |
| 2 | 17.687 | 4.49 | 12.7 | 9.965 | 7.158 | 3.43 | 5.166 |
| 3 | 55.932 | 5.84 | 4.09 | 17.015 | 0.8 | 4.878 | 7.149 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.48109 | 1 | 2.00069 / 25.46 | element 1 |
| 2 | 32.56906 | 3.5 | 1.5924 / 68.4 | element 2 |
| 3 | -64.765941 | 0.1 | air |  |
| 4 | 19.79452 | 2.5 | 1.5924 / 68.4 | element 3 |
| 5 | 55.026576 | d5 | air |  |
| 6 | -98.921349 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 6.932365 | 2.69 | air |  |
| 8 | -24.865861 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 6.542884 | 2.2 | 1.84666 / 23.78 | element 6 |
| 10 | -50.294642 | d10 | air |  |
| 11 | 5.035184 | 2.2 | 1.497 / 81.36 | element 7, asphere |
| 12 | -6.706341 | 0.7 | 2.00069 / 25.46 | element 8 |
| 13 | -9.319617 | 1.102 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.142787 | 1.6 | 1.50957 / 56.36 | element 9, asphere |
| 16 | -6.59822 | 0.4 | air | asphere |
| 17 | -3.543152 | 0.6 | 1.883 / 40.8 | element 10 |
| 18 | 5.800275 | 1.5 | 1.58144 / 40.89 | element 11 |
| 19 | -14.64865 | d19 | air |  |
| 20 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 21 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.0071E-03 | -1.7854E-05 | -1.5312E-06 | 3.7732E-08 |
| 15 | 0 | -7.701E-05 | -4.405E-04 | 1.8921E-04 | -2.285E-05 |
| 16 | 0 | -2.4944E-03 | -9.7573E-04 | 4.2773E-04 | -6.0655E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.593 | mm | 0.0224 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 17.687 | mm | 0.0707 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 55.932 | mm | 0.224 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
