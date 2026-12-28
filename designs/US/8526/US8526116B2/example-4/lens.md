# Zoom lens, 11 elements, 4.99 to 48.08 mm, f/3.94 to 6.81

- lens: US8526116B2/example-4
- source: US8526116B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.99 to 48.08
- f_number: 3.94 to 6.81
- half_field_deg: 39.91 to 4.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 11 elements and 9 aspheric surfaces. The focal length is
4.99 to 48.08 mm at f/3.94 to 6.81, with a half field of 39.91 to 4.66 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.99 | 3.94 | 39.915 | 0.5 | 13.65 | 5.55 | 9.12 | 1.18 |
| 2 | 14.54 | 6.11 | 14.92 | 6.7 | 7.45 | 1.5 | 11.03 | 3.32 |
| 3 | 48.08 | 6.81 | 4.655 | 13.38 | 0.78 | 0.93 | 3.86 | 11.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.64 | 0.6 | 1.91082 / 35.25 | element 1 |
| 2 | 26.599 | 1.3 | air |  |
| 3 | infinity | 12.5 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 34.287 | 2.57 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -17.495 | 0.2 | air | asphere |
| 7 | 13.04 | 2.21 | 1.497 / 81.61 | element 3 |
| 8 | -358.603 | d8 | air |  |
| 9 | 23.806 | 0.45 | 1.8061 / 40.88 | element 4, asphere |
| 10 | 4.014 | 2.69 | air | asphere |
| 11 | -7.645 | 0.4 | 1.7725 / 49.6 | element 5 |
| 12 | -21.35 | 0.2 | air |  |
| 13 | 21.001 | 1.29 | 1.92286 / 20.88 | element 6 |
| 14 | -29.482 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.45 | 3.02 | 1.58313 / 59.38 | element 7, asphere |
| 17 | -39 | 1.73 | air | asphere |
| 18 | 284.896 | 0.5 | 1.91082 / 35.25 | element 8 |
| 19 | 5.213 | 2.49 | 1.4971 / 81.56 | element 9 |
| 20 | -9.795 | d20 | air | asphere |
| 21 | -11.803 | 0.4 | 1.883 / 40.76 | element 10 |
| 22 | 32.483 | d22 | air |  |
| 23 | 30 | 2.33 | 1.53071 / 55.69 | element 11, asphere |
| 24 | -8.37 | 0.6 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -6.73485E-05 | -1.91241E-07 | 6.59739E-09 | -4.51795E-11 |
| 6 | 0 | -8.11814E-06 | -2.3324E-07 | 3.97526E-09 | -1.65226E-11 |
| 9 | 0 | -3.02998E-04 | -1.17258E-05 | 3.33223E-07 | 5.63001E-10 |
| 10 | 0 | -1.17291E-03 | -6.32284E-05 | -2.08134E-06 | -2.77928E-07 |
| 16 | 0 | -4.54822E-04 | -1.39454E-05 | -9.72912E-07 | -4.50729E-08 |
| 17 | 0 | -1.77671E-04 | -1.7884E-05 | -2.4505E-06 | 5.39837E-08 |
| 20 | 0 | 5.29117E-04 | 8.02554E-06 | 4.10645E-06 | -1.95603E-07 |
| 23 | 0 | -6.6286E-04 | 1.10689E-04 | -8.48041E-06 | 1.69964E-07 |
| 24 | 0 | -1.16707E-05 | 1.86095E-04 | -1.39048E-05 | 2.82049E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.99 | mm | 0.02 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 14.54 | mm | 0.0582 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 48.08 | mm | 0.192 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
