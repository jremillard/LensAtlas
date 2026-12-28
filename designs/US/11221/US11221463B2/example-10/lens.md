# Zoom lens, 13 elements, 8.12 to 24.5 mm, f/4.08

- lens: US11221463B2/example-10
- source: US11221463B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.12 to 24.5
- f_number: 4.08
- half_field_deg: 57.34 to 24.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 8 aspheric surfaces. The focal length is 8.12 to 24.5 mm at f/4.08,
with a half field of 57.34 to 24.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d9 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 8.12 | 4.08 | 57.335 | 25.55 | 25.31 | 1 | 15.78 |
| 2 | 14.11 | 4.08 | 39.095 | 9 | 14.52 | 14.84 | 16.98 |
| 3 | 24.5 | 4.08 | 24.555 | 2 | 4.93 | 36.77 | 20.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.655 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 18.253 | 1.55 | air |  |
| 3 | 20.505 | 2.5 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 10.549 | 12.8 | air | asphere |
| 5 | -33.462 | 1.8 | 1.437 / 95.1 | element 3 |
| 6 | 35.22 | 4.91 | 1.90043 / 37.37 | element 4 |
| 7 | -327.767 | d7 | air |  |
| 8 | 39.857 | 2.1 | 1.55332 / 71.68 | element 5, asphere |
| 9 | 177.985 | d9 | air | asphere |
| 10 | infinity | 1.3 | air | stop |
| 11 | 15.005 | 6.27 | 1.497 / 81.54 | element 6, asphere |
| 12 | -92.931 | 2.41 | air | asphere |
| 13 | 35.061 | 2.08 | 1.437 / 95.1 | element 7 |
| 14 | 260.524 | 1 | 1.816 / 46.62 | element 8 |
| 15 | 21.619 | 0.6 | air |  |
| 16 | 30.355 | 4.53 | 1.497 / 81.61 | element 9 |
| 17 | -9.731 | 0.9 | 1.816 / 46.62 | element 10 |
| 18 | 17.803 | 3.74 | 1.54072 / 47.23 | element 11 |
| 19 | -15.828 | d19 | air |  |
| 20 | 31.573 | 4.8 | 1.4971 / 81.56 | element 12, asphere |
| 21 | -59.56 | 1 | air | asphere |
| 22 | -67.926 | 1.5 | 2.001 / 29.13 | element 13 |
| 23 | -261.754 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.92584E-05 | -8.39791E-08 | 5.75328E-11 | -4.27366E-13 |
| 4 | -0.781 | 1.70583E-05 | 5.38913E-08 | -1.73871E-09 | 2.42852E-12 |
| 8 | 0 | -7.7525E-06 | 9.15822E-08 | 0 | 0 |
| 9 | 0 | -1.4548E-07 | 9.2358E-08 | 0 | 0 |
| 11 | 0 | -4.31833E-06 | 4.1758E-08 | -4.15153E-10 | 0 |
| 12 | 0 | 1.64697E-05 | -3.69696E-08 | -9.62939E-10 | 0 |
| 20 | 0 | 1.48594E-06 | 3.10005E-08 | 0 | 0 |
| 21 | 0 | 1.01577E-05 | 1.29864E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.12 | mm | 0.0325 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.335 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 14.11 | mm | 0.0564 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 24.5 | mm | 0.098 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
