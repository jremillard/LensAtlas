# Zoom lens, 12 elements, 5.2 to 19.4 mm, f/3.6 to 5.2

- lens: US7995284B2/embodiment-5
- source: US7995284B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 19.4
- f_number: 3.6 to 5.2
- half_field_deg: 37.9 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 12
elements and 9 aspheric surfaces. The focal length is 5.2 to 19.4 mm at f/3.6 to 5.2, with a half
field of 37.9 to 10.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 3.6 | 37.9 | 0.42 | 5.83 | 8.11 | 1.2 |
| 2 | 10 | 3.9 | 20.7 | 3.79 | 2.45 | 4.6 | 4.71 |
| 3 | 19.4 | 5.2 | 10.9 | 5.83 | 0.42 | 0.84 | 8.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.941 | 0.6 | 1.9229 / 20.8 | element 1 |
| 2 | 9.453 | 2 | air |  |
| 3 | infinity | 7.4 | 1.9037 / 31.3 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 9.619 | 1.94 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -17.603 | d6 | air | asphere |
| 7 | -50 | 0.6 | 1.8513 / 40.1 | element 3, asphere |
| 8 | 5.181 | 0.85 | air | asphere |
| 9 | -49.641 | 0.4 | 1.883 / 40.8 | element 4 |
| 10 | 7.076 | 1.45 | 1.8467 / 23.7 | element 5 |
| 11 | -8.681 | 0.3 | air |  |
| 12 | -5.454 | 0.4 | 1.883 / 40.8 | element 6 |
| 13 | -59.741 | d13 | air |  |
| 14 | 10.498 | 1.32 | 1.5831 / 59.4 | element 7, asphere |
| 15 | -12.444 | 0.18 | air | asphere |
| 16 | infinity | 1.3 | air | stop |
| 17 | infinity | d17 | air |  |
| 18 | 12.302 | 2 | 1.5831 / 59.4 | element 8, asphere |
| 19 | -5.5 | 0.4 | 1.7174 / 26.5 | element 9 |
| 20 | -11.578 | d20 | air |  |
| 21 | 18.683 | 0.4 | 2.0006 / 25.45 | element 10 |
| 22 | 5.508 | 1.45 | air |  |
| 23 | 8.692 | 1.5 | 1.4875 / 70.4 | element 11 |
| 24 | -32.08 | 5.24 | air |  |
| 25 | -31.353 | 1.5 | 1.525 / 56.5 | element 12, asphere |
| 26 | -12.766 | 3 | air | asphere |
| 27 | infinity | 0.5 | 1.5567 / 58.5 |  |
| 28 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.901 | -1.2047E-05 | 9.4174E-07 | -1.2204E-07 | 3.474E-09 |
| 6 | -0.872 | 1.006E-04 | 3.4153E-07 | -1.3464E-07 | 4.3709E-09 |
| 7 | 0 | 5.8569E-04 | 1.0981E-06 | -1.6744E-06 | 1.0015E-07 |
| 8 | 0 | -6.8168E-04 | 2.9119E-05 | -5.7788E-06 | 2.5139E-07 |
| 14 | 0.309 | -9.7309E-05 | 7.2718E-05 | -2.6299E-06 | 8.5412E-07 |
| 15 | -1.828 | 3.0414E-04 | 7.6944E-05 | -4.7384E-06 | 1.1493E-06 |
| 18 | 0.192 | -1.9239E-04 | 4.2909E-06 | -7.7217E-08 | 6.0381E-09 |
| 25 | 52.877 | 1.6956E-03 | -8.4825E-05 | -2.0444E-07 | 0 |
| 26 | 0 | 2.1921E-03 | -1.3578E-04 | 3.1535E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 19.4 | mm | 0.0776 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
