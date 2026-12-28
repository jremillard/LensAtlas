# Zoom lens, 13 elements, 48.85 to 77 mm, f/2.5 to 3.2

- lens: US8068289B2/example-3
- source: US8068289B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 48.85 to 77
- f_number: 2.5 to 3.2
- half_field_deg: 27.93 to 18.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 48.85 to 77 mm at f/2.5
to 3.2, with a half field of 27.93 to 18.59 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d14 | d18 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 48.85 | 2.5 | 27.93 | 38.51 | 9.62 | 0.76 | 10.9 | 14.483986 |
| 2 | 62.7 | 2.85 | 22.44 | 21.05 | 12.27 | 7.11 | 19.35 | 14.489069 |
| 3 | 77 | 3.2 | 18.59 | 7.8 | 12.56 | 18.6 | 20.83 | 14.488494 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.968 | 9.4 | 1.8044 / 39.6 | element 1 |
| 2 | -1917.291 | 0.25 | air |  |
| 3 | 66.996 | 4 | 1.48749 / 70.2 | element 2 |
| 4 | 33.183 | 15.04 | air |  |
| 5 | -101.584 | 2.5 | 1.48749 / 70.2 | element 3 |
| 6 | 36.013 | 6.32 | air |  |
| 7 | 50.072 | 4.5 | 1.60562 / 43.7 | element 4 |
| 8 | 129.707 | d8 | air |  |
| 9 | 83.077 | 4.4 | 1.64 / 60.1 | element 5, asphere |
| 10 | -128.042 | 7 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -253.928 | 7.3 | 1.7725 / 49.6 | element 6 |
| 13 | -34.913 | 2.2 | 1.74077 / 27.8 | element 7 |
| 14 | -104.388 | d14 | air |  |
| 15 | 94.595 | 5.45 | 1.834 / 37.2 | element 8 |
| 16 | -138.906 | 1.69 | air |  |
| 17 | -64.95 | 1.8 | 1.62004 / 36.3 | element 9, asphere |
| 18 | 53.965 | d18 | air |  |
| 19 | -57.656 | 3 | 1.84666 / 23.8 | element 10 |
| 20 | 102.653 | 11.3 | 1.48749 / 70.2 | element 11 |
| 21 | -62.527 | 0.25 | air |  |
| 22 | -2569.051 | 6.1 | 1.788 / 47.4 | element 12 |
| 23 | -97.611 | 0.25 | air |  |
| 24 | 99.183 | 10.4 | 1.77071 / 23 | element 13 |
| 25 | -212.253 | 5 | air |  |
| 26 | infinity | 46.25 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | -0.603718 | 2.23798E-07 | -1.1333E-09 | 3.04999E-12 |
| 17 | 0.00193656 | 1.30289E-07 | -1.61419E-09 | 5.48305E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.85 | mm | 0.195 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 62.7 | mm | 0.251 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 77 | mm | 0.308 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
