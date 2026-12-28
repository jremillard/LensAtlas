# Zoom lens, 8 elements, 38.818 to 144.789 mm, f/5.99 to 12.86

- lens: US7006302B2/example-5
- source: US7006302B2
- example: Example 5, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.818 to 144.789
- f_number: 5.99 to 12.86
- half_field_deg: 28.3 to 8.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image-formation lens,system and imaging system
using the same". It has 8 elements and 4 aspheric surfaces. The focal length is 38.818 to 144.789 mm
at f/5.99 to 12.86, with a half field of 28.3 to 8.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 38.818 | 5.99 | 28.3 | 5.13 | 10.28 | 8 |
| 2 | 75.51 | 8.91 | 15.48 | 12.92 | 5.2 | 23.65 |
| 3 | 144.789 | 12.86 | 8.35 | 18.3 | 1.63 | 51.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.913 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -29.024 | 0.2 | air |  |
| 3 | 22.304 | 3.49 | 1.497 / 81.54 | element 2 |
| 4 | -82.843 | d4 | air |  |
| 5 | infinity | 1.16 | air | stop |
| 6 | -35.819 | 1.1 | 1.84666 / 23.78 | element 3 |
| 7 | -205.156 | 0.55 | air |  |
| 8 | 40.18 | 3.48 | 1.61293 / 37 | element 4 |
| 9 | -5.998 | 1.1 | 1.788 / 47.37 | element 5 |
| 10 | 33.46 | 0.44 | air |  |
| 11 | 26.158 | 3.8 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -9.658 | d12 | air | asphere |
| 13 | -53.278 | 3.3 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -82.182 | 2.5 | air | asphere |
| 15 | -11 | 1.5 | 1.7725 / 49.6 | element 8 |
| 16 | 5177.747 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -9.45451E-05 | 2.2776E-06 | -1.17696E-08 | 1.93175E-09 |
| 12 | 0 | 2.00136E-05 | 2.34827E-06 | -1.3289E-07 | 4.70455E-09 |
| 13 | 0 | 1.68265E-05 | -4.31675E-06 | 5.16556E-08 | -1.85108E-10 |
| 14 | 0 | -1.06547E-04 | -4.35529E-06 | 4.02358E-08 | -2.04606E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.818 | mm | 0.155 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.3 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 75.51 | mm | 0.302 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.48 deg, position 2 | 21.633 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 144.789 | mm | 0.579 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.35 deg, position 3 | 21.633 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
