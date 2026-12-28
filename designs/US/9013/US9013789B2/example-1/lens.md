# Zoom lens, 8 elements, 3.18 to 7.95 mm, f/1.85 to 3.1

- lens: US9013789B2/example-1
- source: US9013789B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.18 to 7.95
- f_number: 1.85 to 3.1
- half_field_deg: 46.7 to 21.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 3.18 to 7.95 mm at f/1.85 to 3.1, with a half
field of 46.7 to 21.64 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d9 | d17 |
|---|---|---|---|---|---|---|
| 1 | 3.18 | 1.85 | 46.695 | 12.1 | 7.13 | 0 |
| 2 | 7.95 | 3.1 | 21.64 | 3.55 | 0.96 | 6.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.791 | 0.8 | 1.7859 / 44.2 | element 1 |
| 2 | 8.7843 | 3.04 | air |  |
| 3 | -22.1777 | 2.1 | 1.53389 / 56 | element 2, asphere |
| 4 | -18.395 | 0.67 | air | asphere |
| 5 | 158.3861 | 0.7 | 1.7859 / 44.2 | element 3 |
| 6 | 5.9611 | 2.5 | air |  |
| 7 | 8.191 | 1.53 | 1.92286 / 18.9 | element 4 |
| 8 | 11.8859 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 11.4416 | 1.5 | 1.53389 / 56 | element 5, asphere |
| 11 | 58.5954 | 0.1 | air | asphere |
| 12 | 9.4968 | 4.15 | 1.497 / 81.5 | element 6 |
| 13 | -11.2458 | 0.9 | air |  |
| 14 | 14.6399 | 0.7 | 1.92286 / 20.9 | element 7 |
| 15 | 6.0474 | 1.02 | air |  |
| 16 | 17.2969 | 2.25 | 1.51742 / 52.4 | element 8 |
| 17 | -15.0096 | d17 | air |  |
| 18 | infinity | 1.01 | 1.51633 / 64.1 |  |
| 19 | infinity | 6.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.92552657E-04 | 1.63491671E-03 | -5.9824347E-05 | -3.12580573E-05 | 3.08631891E-06 | 2.06084921E-07 | -3.30656971E-08 |
| 4 | 0 | -1.78198417E-03 | 2.96047622E-03 | -3.54470466E-04 | -2.14656523E-05 | 3.49680699E-06 | 5.77269401E-07 | 1.80867183E-08 |
| 10 | 0 | 1.88211972E-03 | -1.21236781E-03 | 6.04426291E-04 | -8.55374397E-05 | -4.99070718E-06 | 6.90562953E-07 | 1.79754879E-07 |
| 11 | 0 | 1.76860217E-03 | -2.69165382E-04 | 3.95866507E-04 | -2.23064469E-05 | -9.5228826E-06 | 1.17774794E-06 | -6.42044665E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 7.50984913E-10 | 4.80884982E-10 | -6.15184533E-11 | 0 | 0 | 0 | 0 |
| 4 | -1.28540306E-08 | -1.51109077E-09 | 2.22386867E-10 | 0 | 0 | 0 | 0 |
| 10 | 4.73691904E-09 | -4.62119417E-10 | -2.98496187E-10 | 3.48467387E-11 | -1.45151464E-11 | -3.10163706E-12 | 3.84723135E-13 |
| 11 | 6.39130198E-09 | 3.66073819E-09 | 5.76274981E-11 | -1.74712784E-10 | 3.01771364E-11 | -4.20522148E-13 | -7.01830246E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.18 | mm | 0.0127 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.95 | mm | 0.0318 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
