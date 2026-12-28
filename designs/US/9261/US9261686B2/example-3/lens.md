# Zoom lens, 9 elements, 28.81 to 67.89 mm, f/3.61 to 5.61

- lens: US9261686B2/example-3
- source: US9261686B2
- example: Example 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.81 to 67.89
- f_number: 3.61 to 5.61
- half_field_deg: 36.9 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 9 elements
and 6 aspheric surfaces. The focal length is 28.81 to 67.89 mm at f/3.61 to 5.61, with a half field
of 36.9 to 17.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 28.81 | 3.61 | 36.9 | 30.409 | 3.002 | 7.194 |
| 2 | 43.29 | 4.33 | 26.55 | 13.122 | 7.34 | 10.83 |
| 3 | 67.89 | 5.61 | 17.67 | 1.2 | 13.318 | 19.206 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.815 | 1.5 | 1.8348 / 42.72 | element 1 |
| 2 | 19.6849 | 8.014 | air |  |
| 3 | -182.7875 | 1 | 1.8348 / 42.72 | element 2 |
| 4 | 52.1342 | 2.453 | air |  |
| 5 | 35.4326 | 2.471 | 1.9229 / 20.88 | element 3 |
| 6 | 70.5496 | d6 | air |  |
| 7 | 23.3136 | 3.212 | 1.6188 / 63.85 | element 4, asphere |
| 8 | -138.5374 | 4.705 | air | asphere |
| 9 | infinity | 1.2 | air | stop |
| 10 | 17.762 | 2.863 | 1.497 / 81.61 | element 5 |
| 11 | 398.8618 | 0.9 | 1.6477 / 33.84 | element 6 |
| 12 | 14.7952 | 2.5 | air |  |
| 13 | 31.0267 | 2.356 | 1.5831 / 59.46 | element 7, asphere |
| 14 | -67.3355 | d14 | air | asphere |
| 15 | 785.3945 | 0.8 | 1.8061 / 40.73 | element 8, asphere |
| 16 | 26.5095 | d16 | air | asphere |
| 17 | -50 | 2.498 | 1.7552 / 27.53 | element 9 |
| 18 | -29.93 | 28.736 | air |  |
| 19 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -3.29958E-06 | -4.71983E-08 | 3.20268E-10 |
| 8 | 0 | 6.88211E-06 | -3.44571E-08 | 2.73628E-10 |
| 13 | 0 | 1.09085E-06 | -3.76634E-08 | 2.22902E-09 |
| 14 | 0 | 8.39798E-06 | -3.39205E-08 | 2.61502E-09 |
| 15 | 0 | -8.84129E-07 | -1.40356E-07 | 6.574E-10 |
| 16 | 0 | 1.47472E-05 | -2.44386E-07 | 8.7116E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.81 | mm | 0.115 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 43.29 | mm | 0.173 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 67.89 | mm | 0.272 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
