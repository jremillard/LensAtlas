# Zoom lens, 8 elements, 3.19 to 7.98 mm, f/1.84 to 3.1

- lens: US8824058B2/example-3
- source: US8824058B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.19 to 7.98
- f_number: 1.84 to 3.1
- half_field_deg: 46.62 to 21.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 3.19 to 7.98 mm at f/1.84 to 3.1, with a half
field of 46.62 to 21.61 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d9 | d17 |
|---|---|---|---|---|---|---|
| 1 | 3.19 | 1.84 | 46.615 | 12.05 | 7.1 | 0 |
| 2 | 7.98 | 3.1 | 21.61 | 3.55 | 0.95 | 6.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.0197 | 0.8 | 1.7859 / 44.2 | element 1 |
| 2 | 8.8085 | 3.13 | air |  |
| 3 | -29.3048 | 2.54 | 1.53389 / 56 | element 2, asphere |
| 4 | -15.3177 | 0.26 | air | asphere |
| 5 | -387.3951 | 0.7 | 1.7859 / 44.2 | element 3 |
| 6 | 5.9157 | 2.44 | air |  |
| 7 | 7.9344 | 1.56 | 1.92286 / 18.9 | element 4 |
| 8 | 11.3636 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 11.4802 | 1.5 | 1.53389 / 56 | element 5, asphere |
| 11 | 59.6824 | 0.1 | air | asphere |
| 12 | 9.5074 | 4.2 | 1.497 / 81.5 | element 6 |
| 13 | -11.0673 | 0.92 | air |  |
| 14 | 14.9169 | 0.74 | 1.92286 / 20.9 | element 7 |
| 15 | 6.0354 | 0.95 | air |  |
| 16 | 17.4298 | 2.23 | 1.51742 / 52.4 | element 8 |
| 17 | -14.7168 | d17 | air |  |
| 18 | infinity | 1.01 | 1.51633 / 64.1 |  |
| 19 | infinity | 6.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.92896399E-04 | 1.59073904E-03 | -5.69315036E-05 | -3.09012532E-05 | 3.08376455E-06 | 2.01913214E-07 | -3.35542117E-08 |
| 4 | 0 | -2.13763767E-03 | 2.91750862E-03 | -3.58929668E-04 | -2.16238082E-05 | 3.52532145E-06 | 5.8503576E-07 | 1.83747727E-08 |
| 10 | 0 | 1.76132207E-03 | -1.20250122E-03 | 6.05031687E-04 | -8.55614525E-05 | -4.99565629E-06 | 6.90298187E-07 | 1.79779961E-07 |
| 11 | 0 | 1.62917632E-03 | -2.5432699E-04 | 3.97279047E-04 | -2.21530506E-05 | -9.51075191E-06 | 1.17877317E-06 | -6.41427571E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 7.17802063E-10 | 4.82375497E-10 | -6.07407734E-11 | 0 | 0 | 0 | 0 |
| 4 | -1.27915817E-08 | -1.5032164E-09 | 2.23818828E-10 | 0 | 0 | 0 | 0 |
| 10 | 4.74445204E-09 | -4.60842095E-10 | -2.98218247E-10 | 3.48935761E-11 | -1.45031348E-11 | -3.10067265E-12 | 3.84662428E-13 |
| 11 | 6.39564855E-09 | 3.66096527E-09 | 5.76689611E-11 | -1.74705742E-10 | 3.01805056E-11 | -4.18867888E-13 | -7.01204898E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.19 | mm | 0.0128 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 7.98 | mm | 0.0319 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
