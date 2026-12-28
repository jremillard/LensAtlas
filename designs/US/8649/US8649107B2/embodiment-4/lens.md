# Zoom lens, 7 elements, 18.54 to 34.92 mm, f/4.06 to 5.65

- lens: US8649107B2/embodiment-4
- source: US8649107B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 34.92
- f_number: 4.06 to 5.65
- half_field_deg: 40.13 to 21.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 7 elements
and 5 aspheric surfaces. The focal length is 18.54 to 34.92 mm at f/4.06 to 5.65, with a half field
of 40.13 to 21.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 18.54 | 4.06 | 40.13 | 16.676 | 4.332 | 2.972 |
| 2 | 26.99 | 4.88 | 27.77 | 7.013 | 4.428 | 8.663 |
| 3 | 34.92 | 5.65 | 21.77 | 2.2 | 4.501 | 14.019 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.658 | 1 | 1.85135 / 40.1038 | element 1, asphere |
| 2 | 12.581 | 3.647 | air | asphere |
| 3 | 17.019 | 1.713 | 1.92286 / 20.88 | element 2 |
| 4 | 27.24 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 11.19 | 2.026 | 1.61881 / 63.8544 | element 3, asphere |
| 7 | -41.284 | 2.872 | air | asphere |
| 8 | -40.853 | 0.8 | 1.74077 / 27.76 | element 4 |
| 9 | 14.437 | 1.863 | air |  |
| 10 | 22.414 | 3.136 | 1.63854 / 55.4487 | element 5 |
| 11 | -13.414 | d11 | air |  |
| 12 | -12.7 | 1 | 1.7433 / 49.2208 | element 6, asphere |
| 13 | -173.166 | d13 | air |  |
| 14 | -21723.8 | 1.863 | 1.80518 / 25.4559 | element 7 |
| 15 | -75.773 | 12.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.32893E-06 | -2.24458E-08 | 1.93285E-10 | -3.44752E-13 |
| 2 | -0.79419 | 3.30162E-05 | 7.76097E-08 | -2.39035E-10 | 5.45533E-12 |
| 6 | 0 | -4.90289E-05 | -2.12834E-06 | 1.14436E-07 | -2.83441E-09 |
| 7 | 0 | 7.50664E-05 | -2.41299E-06 | 1.64349E-07 | -4.00687E-09 |
| 12 | 0 | -1.3304E-04 | -9.95477E-07 | -1.21652E-08 | -1.47053E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 26.99 | mm | 0.108 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 34.92 | mm | 0.14 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
