# Zoom lens, 5 elements, 6.12 to 17.81 mm, f/2.94 to 5.41

- lens: US7679838B2/example-2
- source: US7679838B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 17.81
- f_number: 2.94 to 5.41
- half_field_deg: 30.12 to 11.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus including the
same". It has 5 elements and 6 aspheric surfaces. The focal length is 6.12 to 17.81 mm at f/2.94 to
5.41, with a half field of 30.12 to 11.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 6.12 | 2.94 | 30.12 | 10.45 | 1.13 | 7.8 |
| 2 | 11.57 | 4.05 | 17.06 | 4.05 | 1.75 | 12.22 |
| 3 | 17.81 | 5.41 | 11.27 | 1.36 | 2.1 | 17.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.399 | 0.6 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 4.638 | 0.4 | 1.62524 / 25.3 | element 2 |
| 3 | 6.398 | d3 | air | asphere |
| 4 | 4.121 | 2.39 | 1.58313 / 59.4 | element 3, asphere |
| 5 | -10.859 | 0.25 | air |  |
| 6 | 9.835 | 0.56 | 1.7552 / 27.5 | element 4 |
| 7 | 2.985 | d7 | air | asphere |
| 8 | 15.879 | 1.35 | 1.71999 / 50.2 | element 5, asphere |
| 9 | -14.398 | d9 | air | asphere |
| 10 | infinity | 1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.45 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -80.0145 | -5.62171E-04 | 5.99271E-05 | -9.36504E-07 | -1.43218E-08 |
| 3 | -0.293576 | 9.95239E-04 | -1.1384E-04 | 1.65856E-05 | -5.79134E-07 |
| 4 | -0.645618 | -1.57415E-03 | -8.00231E-05 | -8.59288E-06 | 4.87138E-07 |
| 7 | -0.532882 | 3.61062E-03 | -1.82861E-05 | -8.7946E-05 | -2.59034E-06 |
| 8 | 0 | 5.59331E-03 | 2.01694E-04 | 9.70049E-06 | -1.53705E-06 |
| 9 | -13.9092 | 2.46004E-03 | 2.28122E-04 | 3.36471E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.45 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.57 | mm | 0.0463 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.81 | mm | 0.0712 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the vertex and the edge of the front surface of the second lens
  unit. So the front surface of that unit, surface 4, is taken.
