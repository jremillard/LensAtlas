# Zoom lens, 14 elements, 12.24 to 81.99 mm, f/4.04 to 5.76

- lens: US8339714B2/example-4
- source: US8339714B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 81.99
- f_number: 4.04 to 5.76
- half_field_deg: 44.45 to 7.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 14 elements and 8 aspheric surfaces. The focal length is 12.24 to 81.99 mm at
f/4.04 to 5.76, with a half field of 44.45 to 7.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 4.04 | 44.455 | 0.8 | 32.98 | 24 | 1.8 | 3.14 |
| 2 | 30 | 4.98 | 20.27 | 17.09 | 16.69 | 10.09 | 4.63 | 14.22 |
| 3 | 81.99 | 5.76 | 7.475 | 32.78 | 1 | 1.01 | 14.17 | 13.76 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.076 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 35.547 | 6.68 | 1.804 / 46.57 | element 2 |
| 3 | 170.821 | d3 | air |  |
| 4 | 107.113 | 1.2 | 1.883 / 40.76 | element 3 |
| 5 | 14 | 8.48 | air |  |
| 6 | -68.521 | 1.1 | 1.883 / 40.76 | element 4 |
| 7 | 20.873 | 5.8 | 1.84666 / 23.78 | element 5 |
| 8 | -99.606 | 0.1 | air |  |
| 9 | 551.574 | 2.8 | 1.7331 / 48.9 | element 6, asphere |
| 10 | 2584.679 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 16.97 | 5.07 | 1.497 / 81.54 | element 7, asphere |
| 13 | -44.281 | 0.33 | air | asphere |
| 14 | 21.45 | 3.67 | 1.51633 / 64.14 | element 8 |
| 15 | -161.75 | 1.8 | 1.883 / 40.76 | element 9 |
| 16 | 11.765 | 6.3 | 1.497 / 81.54 | element 10 |
| 17 | -21.113 | d17 | air | asphere |
| 18 | -392.081 | 2.4 | 1.84666 / 23.78 | element 11 |
| 19 | -17.145 | 1 | 1.76802 / 49.24 | element 12 |
| 20 | 13.049 | d20 | air | asphere |
| 21 | 21.911 | 7.24 | 1.58913 / 61.25 | element 13, asphere |
| 22 | -16.189 | 0.1 | air | asphere |
| 23 | -22.665 | 1.6 | 1.91082 / 35.25 | element 14 |
| 24 | 109.965 | 13.7 | air |  |
| 25 | infinity | 4 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | 5.66744E-08 | -1.13783E-08 | 9.08541E-10 | -6.23873E-12 | 1.37746E-14 |
| 10 | 0 | -1.26421E-05 | -5.69417E-08 | 1.14139E-09 | -8.18677E-12 | 1.66328E-14 |
| 12 | 0 | -2.67354E-05 | 3.67269E-07 | -6.65269E-09 | 5.50236E-11 | -1.54305E-13 |
| 13 | 0 | 2.06837E-05 | 5.53783E-07 | -9.88399E-09 | 8.14377E-11 | -2.27579E-13 |
| 17 | 0 | 1.78718E-05 | -3.57782E-07 | 7.19229E-09 | -5.40603E-11 | 0 |
| 20 | 0 | -4.67726E-06 | 3.78195E-07 | -1.15641E-08 | 7.88096E-11 | 0 |
| 21 | 0 | 1.83991E-06 | 2.19003E-07 | -3.50794E-09 | 4.37525E-11 | -2.07999E-13 |
| 22 | 0 | 3.44691E-05 | 7.33532E-08 | 1.00896E-09 | 6.33402E-12 | -8.66586E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.455 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 81.99 | mm | 0.328 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
