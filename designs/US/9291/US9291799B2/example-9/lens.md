# Zoom lens, 9 elements, 3.5 to 9.97 mm, f/2.42 to 4.69

- lens: US9291799B2/example-9
- source: US9291799B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5 to 9.97
- f_number: 2.42 to 4.69
- half_field_deg: 34.26 to 12.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, image pickup apparatus using the
same, and information processing apparatus". It has 9 elements and 12 aspheric surfaces. The focal
length is 3.5 to 9.97 mm at f/2.42 to 4.69, with a half field of 34.26 to 12.62 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 3.5 | 2.42 | 34.26 | 7.37 | 2.21 | 1.11 |
| 2 | 5.88 | 3.46 | 21.085 | 4.26 | 0.89 | 5.53 |
| 3 | 9.97 | 4.69 | 12.62 | 0.75 | 2 | 7.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200 | 0.4 | 1.7432 / 49.29 | element 1, asphere |
| 2 | 3.718 | 1.17 | air | asphere |
| 3 | infinity | 4.7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.36 | air |  |
| 5 | 9.176 | 0.65 | 1.94595 / 17.98 | element 2 |
| 6 | 13.521 | d6 | air |  |
| 7 | infinity | -0.5 | air | stop |
| 8 | 3.726 | 1.47 | 1.4971 / 81.56 | element 3, asphere |
| 9 | -200 | 0.5 | air | asphere |
| 10 | 4.272 | 0.68 | 1.497 / 81.54 | element 4 |
| 11 | 5.404 | 0.4 | 1.84666 / 23.78 | element 5 |
| 12 | 2.915 | 0.35 | air |  |
| 13 | 5.541 | 1.36 | 1.53071 / 55.69 | element 6, asphere |
| 14 | -20.888 | d14 | air | asphere |
| 15 | -30.069 | 0.83 | 1.53071 / 55.69 | element 7, asphere |
| 16 | -4.382 | 0.33 | air | asphere |
| 17 | -3.648 | 0.4 | 1.53071 / 55.69 | element 8, asphere |
| 18 | 11.604 | d18 | air | asphere |
| 19 | 9.134 | 0.9 | 1.53071 / 55.69 | element 9, asphere |
| 20 | -21.902 | 0.3 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.10887E-04 | -1.80526E-05 | 0 | 0 |
| 2 | -0.045 | -1.05933E-03 | 3.61669E-05 | -1.2585E-05 | 0 |
| 8 | -3.915 | 7.12568E-03 | -6.95418E-04 | 5.50787E-05 | -3.59307E-06 |
| 9 | -5 | -4.19834E-04 | -2.98233E-05 | -1.0848E-05 | -1.12836E-07 |
| 13 | 0 | 1.92644E-03 | 3.92004E-04 | 0 | 0 |
| 14 | -5 | 3.71789E-03 | 4.37689E-04 | 0 | 0 |
| 15 | 0 | 1.26632E-03 | 3.69974E-04 | 0 | 0 |
| 16 | 0 | 2.73328E-03 | 6.50183E-04 | 0 | 0 |
| 17 | 0 | 1.51907E-03 | 7.73469E-04 | 0 | 0 |
| 18 | 0 | -9.06073E-04 | 2.33247E-04 | 1.92356E-05 | 0 |
| 19 | 0 | 5E-04 | -1E-04 | 6.33643E-05 | 0 |
| 20 | 0 | 5E-04 | 1E-04 | 8.08672E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 5.88 | mm | 0.0235 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 9.97 | mm | 0.0399 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
