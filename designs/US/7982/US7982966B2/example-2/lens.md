# Zoom lens, 12 elements, 4.76 to 16.83 mm, f/3.43 to 5.32

- lens: US7982966B2/example-2
- source: US7982966B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 16.83
- f_number: 3.43 to 5.32
- half_field_deg: 40.06 to 12.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
forming an image of an object". It has 12 elements and 4 aspheric surfaces. The focal length is 4.76
to 16.83 mm at f/3.43 to 5.32, with a half field of 40.06 to 12.25 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.76 | 3.43 | 40.06 | 1.2174 | 7.8909 | 6.9417 | 5.709 | 0.602425 |
| 2 | 10.895 | 4.38 | 18.62 | 6.282 | 2.8265 | 3.3531 | 9.2974 | 0.601956 |
| 3 | 16.8301 | 5.32 | 12.25 | 8.0585 | 1.05 | 1.1 | 11.5506 | 0.601675 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.7424 | 0.8 | 1.94594 / 17.98 | element 1 |
| 2 | 9.3864 | 1.95 | air |  |
| 3 | 21.6083 | 0.8 | 1.94594 / 17.98 | element 2 |
| 4 | 12.2621 | 1.95 | air |  |
| 5 | infinity | 10 | 1.883 / 40.76 |  |
| 6 | infinity | 0.3 | air |  |
| 7 | 16.8349 | 2.6 | 1.77377 / 47.17 | element 3, asphere |
| 8 | -17.3291 | d8 | air |  |
| 9 | -30.3831 | 0.8 | 1.85135 / 40.1 | element 4 |
| 10 | 9.5012 | 1 | air | asphere |
| 11 | -33.3537 | 0.8 | 1.816 / 46.62 | element 5 |
| 12 | 7.2272 | 1.38 | 1.94594 / 17.98 | element 6 |
| 13 | 51.7364 | d13 | air |  |
| 14 | 6.1623 | 1.46 | 1.58913 / 61.25 | element 7, asphere |
| 15 | -32.7052 | 0.5 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 16.2574 | 1.85 | 1.6516 / 58.55 | element 8 |
| 18 | -3.7749 | 0.8 | 1.83481 / 42.71 | element 9 |
| 19 | 9.8126 | d19 | air |  |
| 20 | 11.0508 | 2.15 | 1.60602 / 57.44 | element 10 |
| 21 | -11.7394 | 0.2 | air | asphere |
| 22 | 6.0262 | 2.05 | 1.497 / 81.54 | element 11 |
| 23 | 24.0461 | 0.8 | 1.92286 / 20.88 | element 12 |
| 24 | 5.4797 | d24 | air |  |
| 25 | infinity | 0.55 | 1.54437 / 70.51 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -4.8785 | 4.8309E-05 | -8.3247E-07 | 1.715E-09 | 4.4539E-11 |
| 10 | -10 | 1.3364E-03 | -5.0474E-05 | 1.5973E-06 | 1.2041E-08 |
| 14 | -0.555 | 1.9519E-04 | 1.4324E-05 | 1.3179E-06 | -6.5285E-09 |
| 21 | -0.7548 | 3.9638E-04 | 1.243E-07 | 4.3306E-07 | -2.1186E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5999 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.895 | mm | 0.0436 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 16.8301 | mm | 0.0673 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6001 | mm | 0.00842 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
