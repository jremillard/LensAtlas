# Zoom lens, 13 elements, 16.48 to 33.95 mm, f/4.11 to 4.09

- lens: US9817218B2/embodiment-4
- source: US9817218B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 4.11 to 4.09
- half_field_deg: 54 to 31.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SONY CORPORATION from the patent "Zoom lens and imaging apparatus". It has 13
elements and 8 aspheric surfaces. The focal length is 16.48 to 33.95 mm at f/4.11 to 4.09, with a
half field of 54 to 31.78 degrees. The table gives 3 positions.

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
| 1 | 16.48 | 4.11 | 54 | 36.061 | 4.623 | 2.3 | 24.119 |
| 2 | 24 | 4.09 | 41.54 | 16.605 | 4.623 | 2.3 | 32.348 |
| 3 | 33.95 | 4.09 | 31.78 | 3.527 | 4.132 | 2.791 | 42.572 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1500 | 2.8 | 1.77173 / 49.2 | element 1, asphere |
| 2 | 22.588 | 7.199 | air | asphere |
| 3 | 50.601 | 1.8 | 1.83945 / 42.7 | element 2 |
| 4 | 25.233 | 0.15 | 1.53699 / 41.7 | element 3 |
| 5 | 27.185 | 10.64 | air | asphere |
| 6 | -44.437 | 1.7 | 1.80831 / 46.5 | element 4 |
| 7 | -89.064 | 0.763 | air |  |
| 8 | 85.163 | 3.665 | 2.00912 / 29.1 | element 5 |
| 9 | -158.649 | d9 | air |  |
| 10 | -90.12 | 1.388 | 1.57124 / 56 | element 6 |
| 11 | -55.727 | 0.9 | air |  |
| 12 | infinity | 1.371 | air | stop |
| 13 | 24.392 | 2.679 | 1.74688 / 49.3 | element 7, asphere |
| 14 | 17.205 | 6 | 1.49845 / 81.5 | element 8 |
| 15 | -45.779 | d15 | air |  |
| 16 | 190.436 | 2.486 | 1.48914 / 70.3 | element 9, asphere |
| 17 | -44.1 | d17 | air | asphere |
| 18 | 365.493 | 0.9 | 1.80831 / 46.5 | element 10 |
| 19 | 12.943 | 3.929 | 1.49845 / 81.6 | element 11 |
| 20 | 28.735 | 1.945 | air |  |
| 21 | 26.493 | 6.888 | 1.49845 / 81.6 | element 12 |
| 22 | -17.042 | 2.832 | air |  |
| 23 | -36.926 | 1.642 | 1.77767 / 47.1 | element 13, asphere |
| 24 | 62.046 | d24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1 | 1.9907E-05 | -3.0641E-08 | 2.6112E-11 | -1.0865E-14 | 1.04E-18 |
| 2 | -0.4941 | 1.2154E-05 | 4.0288E-08 | -6.4534E-11 | -6.2405E-14 | 0 |
| 5 | -0.9493 | 1.6838E-05 | -1.6203E-08 | -3.7605E-12 | 2.9705E-13 | -2.3084E-16 |
| 13 | 0 | -1.2148E-05 | -2.5966E-08 | 9.5143E-12 | -1.812E-13 | 0 |
| 16 | 0 | -3.8995E-05 | 4.6688E-08 | 6.5982E-10 | 6.4493E-13 | 0 |
| 17 | 0 | -4.0206E-05 | 1.1291E-07 | 4.0421E-10 | -8.7453E-14 | 0 |
| 23 | 0 | -3.7142E-05 | 3.094E-07 | -1.7715E-09 | 1.6105E-12 | 0 |
| 24 | 0 | 7.9921E-08 | 3.6337E-07 | -2.1972E-09 | 5.0729E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00013 or the text next to it |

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
