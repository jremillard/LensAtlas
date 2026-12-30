# Zoom lens, 6 elements, 3.7 to 10.5 mm, f/3.5 to 6

- lens: US8314995B2/table-7
- source: US8314995B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 10.5
- f_number: 3.5 to 6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Variable power optical system and imaging
apparatus". It has 6 elements and 10 aspheric surfaces. The focal length is 3.7 to 10.5 mm at f/3.5
to 6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9. The text puts it between the first and the second lens group, and it moves with
  the second.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.7 | 3.5 | 36.3 | 7.536 | 2.001 | 2.351 |
| 2 | 6.2 | 4.7 | 21.3 | 3.882 | 5.537 | 2.468 |
| 3 | 10.5 | 6 | 12.5 | 0.399 | 1.492 | 9.996 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.77250 / 49.62 | element 1 |
| 2 | 5.620 | 0.73 | air |  |
| 3 | infinity | 4.27 | 1.74400 / 44.9 | prism, filter or cover glass |
| 4 | infinity | 0.1 | air |  |
| 5 | 39.000 | 0.5 | 1.54358 / 55.71 | element 2, asphere |
| 6 | 3.650 | 0.23 | air | asphere |
| 7 | 4.200 | 1.13 | 1.60641 / 27.21 | element 3, asphere |
| 8 | 19.440 | d8 | air | asphere |
| 9 | 3.455 | 2 | 1.49710 / 81.56 | element 4, asphere |
| 10 | -4.695 | 0.76 | air | asphere |
| 11 | 55.630 | 0.6 | 1.60641 / 27.21 | element 5, asphere |
| 12 | 3.550 | d12 | air | asphere |
| 13 | infinity | 1 | 1.54358 / 55.71 | element 6, asphere |
| 14 | -12.730 | d14 | air | asphere |
| 15 | infinity | 3.6 | 1.74400 / 44.9 | prism, filter or cover glass |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.5 | 1.51680 / 64.2 | prism, filter or cover glass |
| 18 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 5.851E-03 | -4.124E-04 | -1.282E-05 |
| 6 | 0 | -6.494E-03 | 3.135E-03 | -3.497E-04 |
| 7 | 0 | -1.4605E-02 | 2.575E-03 | -2.867E-04 |
| 8 | 0 | -5.492E-03 | -1.503E-04 | -4.49E-05 |
| 9 | 0 | -2.841E-03 | -2.563E-04 | -1.386E-04 |
| 10 | 0 | 6.998E-03 | -1.902E-03 | 7.729E-05 |
| 11 | 0 | 1.553E-03 | -3.471E-03 | 5.49E-04 |
| 12 | 0 | -1.7E-04 | -1.412E-03 | 4.615E-04 |
| 13 | 0 | -1.68E-03 | 1.058E-05 | -5.969E-05 |
| 14 | 0 | -1.795E-03 | 6.903E-06 | -4.768E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.0148 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.2 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 6.2 | mm | 0.0248 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.2 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 10.5 | mm | 0.042 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.2 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
