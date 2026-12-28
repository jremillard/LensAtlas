# Zoom lens, 6 elements, 4.3 to 21.5 mm, f/2.42 to 6.22

- lens: US7880974B2/embodiment-1
- source: US7880974B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 21.5
- f_number: 2.42 to 6.22
- half_field_deg: 43.64 to 10.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 8 aspheric surfaces. The focal length is 4.3 to 21.5 mm at f/2.42 to 6.22, with a half field of
43.64 to 10.28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.3 | 2.42 | 43.64 | 17.738 | 3.672 | 2.959 |
| 2 | 9.6 | 3.6 | 22.11 | 5.804 | 10.231 | 2.446 |
| 3 | 21.5 | 6.22 | 10.28 | 0.3 | 22.799 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.514 | 1.05 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 7.311 | 1.85 | air | asphere |
| 3 | 14.569 | 1.8 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 52.197 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 5.482 | 1.65 | 1.62263 / 58.2 | element 3, asphere |
| 7 | -21.626 | 0.15 | air | asphere |
| 8 | 9.266 | 1.4 | 1.816 / 46.6 | element 4 |
| 9 | -13.371 | 0.4 | 1.69895 / 30.1 | element 5 |
| 10 | 3.594 | d10 | air |  |
| 11 | 27.271 | 1.62 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -16.772 | d12 | air | asphere |
| 13 | infinity | 0.4 | 1.51872 / 64.2 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51872 / 64.2 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -10.2254 | -1.56066E-05 | 6.42187E-06 | -1.06845E-07 | 5.41283E-10 |
| 2 | -0.258984 | -4.1713E-04 | 3.01724E-05 | -7.88384E-07 | 8.908E-09 |
| 3 | 1.53691 | -4.06069E-04 | 2.24365E-05 | -5.97089E-07 | 2.85929E-09 |
| 4 | 15.2332 | -3.27571E-04 | 1.76667E-05 | -4.47498E-07 | 3.63841E-10 |
| 6 | 0.758226 | -1.63768E-03 | -7.24417E-05 | -6.04254E-07 | -8.31043E-07 |
| 7 | -19.9931 | -2.51021E-04 | -3.27509E-05 | -3.27582E-06 | -3.59466E-07 |
| 11 | 13.7067 | 2.57947E-04 | -3.59043E-05 | 1.88656E-06 | -4.07037E-08 |
| 12 | 8.81362 | 1.0661E-03 | -3.49601E-05 | 1.4187E-06 | -1.61585E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 21.5 | mm | 0.086 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
