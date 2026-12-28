# Zoom lens, 9 elements, 3.43 to 9.78 mm, f/2.43 to 4.66

- lens: US9291799B2/example-6
- source: US9291799B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.43 to 9.78
- f_number: 2.43 to 4.66
- half_field_deg: 34.8 to 12.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, image pickup apparatus using the
same, and information processing apparatus". It has 9 elements and 12 aspheric surfaces. The focal
length is 3.43 to 9.78 mm at f/2.43 to 4.66, with a half field of 34.8 to 12.86 degrees. The table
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
| 1 | 3.43 | 2.43 | 34.805 | 7.29 | 2.05 | 1.19 |
| 2 | 5.78 | 3.45 | 21.445 | 4.16 | 0.9 | 5.47 |
| 3 | 9.78 | 4.66 | 12.86 | 0.75 | 2.29 | 7.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -293.426 | 0.4 | 1.7432 / 49.29 | element 1, asphere |
| 2 | 3.527 | 1.23 | air | asphere |
| 3 | infinity | 4.7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.19 | air |  |
| 5 | 8.85 | 0.8 | 1.94595 / 17.98 | element 2 |
| 6 | 12.934 | d6 | air |  |
| 7 | infinity | -0.5 | air | stop |
| 8 | 3.942 | 1.46 | 1.4971 / 81.56 | element 3, asphere |
| 9 | -33.818 | 0.5 | air | asphere |
| 10 | 3.756 | 0.93 | 1.497 / 81.54 | element 4 |
| 11 | 6.927 | 0.4 | 2.001 / 29.13 | element 5 |
| 12 | 2.959 | 0.37 | air |  |
| 13 | 5.936 | 1.28 | 1.53367 / 55.82 | element 6, asphere |
| 14 | -12.536 | d14 | air | asphere |
| 15 | -16.239 | 0.78 | 1.53367 / 55.82 | element 7, asphere |
| 16 | -3.786 | 0.32 | air | asphere |
| 17 | -3.172 | 0.4 | 1.53367 / 55.82 | element 8, asphere |
| 18 | 20.485 | d18 | air | asphere |
| 19 | 8.44 | 0.9 | 1.53367 / 55.82 | element 9, asphere |
| 20 | -24.546 | 0.3 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.00933E-04 | -2.55067E-05 | 0 | 0 |
| 2 | -0.352 | -4.77492E-04 | 5.75994E-05 | -1.10487E-05 | 0 |
| 8 | -2.27 | 2.92448E-03 | -2.02194E-04 | 2.17785E-05 | -1.32814E-06 |
| 9 | 5 | 2.6855E-04 | -1.27727E-04 | 2.3853E-05 | -1.78412E-06 |
| 13 | 0 | 6.36307E-04 | 4.47535E-04 | 0 | 0 |
| 14 | -1.519 | 2.04355E-03 | 4.78766E-04 | 0 | 0 |
| 15 | 0 | 1.61081E-03 | 3.75675E-04 | 0 | 0 |
| 16 | 0 | 4.68874E-03 | 6.83603E-04 | 0 | 0 |
| 17 | 0 | 5.92913E-03 | 9.28635E-04 | 0 | 0 |
| 18 | 0 | 1.24836E-03 | 2.11112E-04 | 2.8428E-05 | 0 |
| 19 | 0 | -1.72135E-04 | -1E-04 | 5.71199E-05 | 0 |
| 20 | 0 | -1.40792E-04 | 1E-04 | 6.54713E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.43 | mm | 0.0137 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 5.78 | mm | 0.0231 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 9.78 | mm | 0.0391 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
