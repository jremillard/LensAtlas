# Zoom lens, 13 elements, 16.479 to 34.358 mm, f/4.1

- lens: US12645059B2/example-15
- source: US12645059B2
- example: Example 15, TABLE-US-00043 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.479 to 34.358
- f_number: 4.1
- half_field_deg: 56 to 31.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 13 elements and 6 aspheric surfaces. The focal length is 16.479 to 34.358
mm at f/4.1, with a half field of 56 to 31.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 16.479 | 4.1 | 56 | 20.439 | 3.169 | 0.769 | 5.275 |
| 2 | 24.341 | 4.1 | 41.4 | 8.469 | 3.93 | 1.208 | 13.659 |
| 3 | 34.358 | 4.1 | 31.2 | 0.207 | 4.37 | 2.434 | 22.556 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.20509 | 1.018 | 1.99999 / 19.62 | element 1 |
| 2 | 18.55483 | 3.081 | air |  |
| 3 | 37.00124 | 2.065 | 2 / 23.94 | element 2, asphere |
| 4 | 19.23063 | 12.784 | air | asphere |
| 5 | -46.17336 | 1.1 | 1.49601 / 72.01 | element 3 |
| 6 | 30.86064 | 4.42 | 1.89286 / 20.36 | element 4 |
| 7 | -363.89275 | d7 | air |  |
| 8 | 19.25526 | 2.245 | 1.99997 / 21.34 | element 5 |
| 9 | 34.7831 | 3.762 | air |  |
| 10 | 27.03042 | 0.8 | 1.86072 / 26.16 | element 6 |
| 11 | 10.60563 | 5.16 | 1.58168 / 45.69 | element 7 |
| 12 | -55.23272 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -119.78028 | 2 | 2.00178 / 19.32 | element 8, asphere |
| 15 | 68.675 | 0.05 | air | asphere |
| 16 | 89.00224 | 4.416 | 1.497 / 81.54 | element 9 |
| 17 | -12.70786 | d17 | air |  |
| 18 | -23.58691 | 0.9 | 1.84262 / 23.76 | element 10 |
| 19 | 31.87209 | 1.472 | air |  |
| 20 | 31.87209 | 5 | 1.68893 / 31.16 | element 11, asphere |
| 21 | -19.19076 | 4.789 | air | asphere |
| 22 | -177.46983 | 1 | 1.70966 / 40.49 | element 12 |
| 23 | 26.40011 | d23 | air |  |
| 24 | -990.61209 | 1.957 | 1.92286 / 18.9 | element 13 |
| 25 | -124.99445 | 16.298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -3.3193313 | 8.9466184E-05 | -3.0675143E-07 | 7.9447254E-10 | -1.3537298E-12 | 8.4385892E-16 | 0 | 0 |
| 4 | 0.0211492 | 9.0486992E-05 | -2.1984043E-07 | -2.3610291E-10 | 2.3893106E-12 | -7.3897328E-15 | 0 | 0 |
| 14 | 0 | -2.0719406E-04 | -8.0199339E-08 | -4.0180213E-09 | 7.7739316E-11 | -1.0479556E-12 | 0 | 0 |
| 15 | 0 | -1.4375882E-04 | 2.6450066E-07 | 3.4005309E-09 | -3.7931594E-11 | 1.020379E-13 | 0 | 0 |
| 20 | 0 | -2.5655499E-05 | 3.5762973E-08 | 3.5432722E-10 | -3.7029071E-12 | 2.6970794E-14 | 1.7690716E-16 | -1.7215765E-18 |
| 21 | 0 | 2.5115404E-06 | -3.5910212E-08 | 9.0081497E-11 | 9.6926727E-13 | -2.8707422E-15 | 2.8210773E-16 | -1.1677564E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.479 | mm | 0.0659 | printed | TABLE-US-00043 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.298 | mm | 0.0652 | printed | TABLE-US-00043 or the text next to it |
| f_2 | focal length | position 2 | 24.341 | mm | 0.0974 | printed | TABLE-US-00043 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.298 | mm | 0.0652 | printed | TABLE-US-00043 or the text next to it |
| f_3 | focal length | position 3 | 34.358 | mm | 0.137 | printed | TABLE-US-00043 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.298 | mm | 0.0652 | printed | TABLE-US-00043 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
