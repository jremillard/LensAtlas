# Zoom lens, 13 elements, 16.48 to 33.95 mm, f/4.04 to 4.08

- lens: US9817218B2/embodiment-3
- source: US9817218B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 4.04 to 4.08
- half_field_deg: 54.06 to 31.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SONY CORPORATION from the patent "Zoom lens and imaging apparatus". It has 13
elements and 8 aspheric surfaces. The focal length is 16.48 to 33.95 mm at f/4.04 to 4.08, with a
half field of 54.06 to 31.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 4.04 | 54.06 | 36.036 | 4.637 | 2.3 | 24.419 |
| 2 | 24 | 4.06 | 41.59 | 16.558 | 4.595 | 2.342 | 32.336 |
| 3 | 33.95 | 4.08 | 31.79 | 3.582 | 4.138 | 2.799 | 42.209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1500 | 2.8 | 1.77173 / 49.2 | element 1, asphere |
| 2 | 22.671 | 7.22 | air | asphere |
| 3 | 53.435 | 1.8 | 1.83945 / 42.7 | element 2 |
| 4 | 25.233 | 0.15 | 1.53699 / 41.7 | element 3 |
| 5 | 27.896 | 9.786 | air | asphere |
| 6 | -56.848 | 1.7 | 1.80831 / 46.5 | element 4 |
| 7 | -196.301 | 0.5 | air |  |
| 8 | 69.86 | 3.963 | 2.00912 / 29.1 | element 5 |
| 9 | -173.89 | d9 | air |  |
| 10 | -86.43 | 1.401 | 1.57124 / 56 | element 6 |
| 11 | -53.74 | 0.934 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | 26.196 | 2.8 | 1.74688 / 49.3 | element 7, asphere |
| 14 | 16.26 | 6 | 1.49845 / 81.5 | element 8 |
| 15 | -58.708 | d15 | air |  |
| 16 | 77.4 | 2.893 | 1.48914 / 70.3 | element 9, asphere |
| 17 | -47.907 | d17 | air | asphere |
| 18 | 113.986 | 0.9 | 1.80831 / 46.5 | element 10 |
| 19 | 14.047 | 3.123 | 1.49845 / 81.6 | element 11 |
| 20 | 25.322 | 1.844 | air |  |
| 21 | 22.965 | 6.806 | 1.49845 / 81.6 | element 12 |
| 22 | -18.998 | 3.165 | air |  |
| 23 | -36.848 | 1.435 | 1.77767 / 47.1 | element 13, asphere |
| 24 | 55 | d24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 1.77E-05 | -2.6479E-08 | 2.4386E-11 | -1.2881E-14 | 2.74E-18 |
| 2 | -0.8324 | 1.155E-05 | 3.4842E-08 | -5.4217E-11 | 1.3366E-14 | 0 |
| 5 | -0.7102 | 1.9321E-05 | -8.5467E-09 | -5.8959E-11 | 3.3438E-13 | -4.7284E-16 |
| 13 | 0 | -1.2112E-05 | -2.6747E-08 | 1.1812E-10 | -6.3396E-13 | 0 |
| 16 | 0 | -1.154E-05 | -3.0701E-08 | 4.8632E-10 | -6.7914E-12 | 0 |
| 17 | 0 | -2.0639E-05 | -2.5121E-08 | 5.6597E-10 | -7.3317E-12 | 0 |
| 23 | 0 | -9.4433E-06 | -1.3457E-07 | 7.6058E-10 | -7.6156E-12 | 0 |
| 24 | 0 | 3.0937E-05 | -3.9525E-08 | 2.2625E-10 | -1.7479E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Index: the patent says that the index is at the d line, but 10 of the 11 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and none fits the d line. For
  example, 1.48914 is the glass or plastic with 1.48749 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
