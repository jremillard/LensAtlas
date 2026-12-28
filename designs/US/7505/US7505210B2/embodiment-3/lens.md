# Zoom lens, 12 elements, 6.899 to 33.696 mm, f/3.6 to 3.94

- lens: US7505210B2/embodiment-3
- source: US7505210B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.899 to 33.696
- f_number: 3.6 to 3.94
- half_field_deg: 29.71 to 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 12 elements
and 6 aspheric surfaces. The focal length is 6.899 to 33.696 mm at f/3.6 to 3.94, with a half field
of 29.71 to 6.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.899 | 3.6 | 29.708 | 0.658 | 11.282 | 1.39 | 8.669 | 2 |
| 2 | 12.76 | 3.717 | 16.537 | 5.508 | 6.433 | 3.22 | 3.859 | 4.98 |
| 3 | 33.696 | 3.939 | 6.252 | 11.14048 | 0.8 | 6.948 | 2 | 3.111 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.628 | 0.8 | 1.9229 / 20.884 | element 1 |
| 2 | 14.163 | 2.06 | air |  |
| 3 | infinity | 11.74 | 1.8467 / 23.785 |  |
| 4 | infinity | 0.345 | air |  |
| 5 | 25.297 | 2.251 | 1.7433 / 49.326 | element 2, asphere |
| 6 | -140.649 | 0.1 | air | asphere |
| 7 | 19.783 | 3 | 1.497 / 81.608 | element 3 |
| 8 | -31.752 | d8 | air |  |
| 9 | -43.377 | 0.5 | 1.883 / 40.805 | element 4 |
| 10 | 7.611 | 1.248 | air |  |
| 11 | -17.123 | 0.54 | 1.7725 / 49.624 | element 5 |
| 12 | 7.642 | 1.428 | 1.9229 / 20.884 | element 6 |
| 13 | 146.839 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 9.316 | 2.611 | 1.7308 / 40.5 | element 7, asphere |
| 16 | -52.424 | 0.75 | air | asphere |
| 17 | 9.726 | 3.65 | 1.6477 / 33.841 | element 8 |
| 18 | -5.076 | 0.55 | 1.9229 / 20.884 | element 9 |
| 19 | 116.814 | d19 | air |  |
| 20 | -22.586 | 0.64 | 1.8061 / 33.269 | element 10 |
| 21 | 8.465 | 1.638 | 1.497 / 81.608 | element 11 |
| 22 | -7194.674 | d22 | air |  |
| 23 | 7.937 | 2.6 | 1.5831 / 59.461 | element 12, asphere |
| 24 | 27.627 | d24 | air | asphere |
| 25 | infinity | 1.7 | 1.5168 / 64.198 |  |
| 26 | infinity | 1.12 | air |  |
| 27 | infinity | 0.5 | 1.5168 / 64.198 |  |
| 28 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.56E-05 | -2.26E-07 | 1.56E-10 | -7.25E-11 |
| 6 | 0 | -2.85E-05 | -1.53E-07 | -2.4E-10 | -6.69E-11 |
| 15 | 0 | 2.49E-04 | 5.48E-06 | 6.95E-10 | 2.83E-09 |
| 16 | 0 | 2.47E-04 | 4.8E-06 | -1.18E-07 | 1.24E-09 |
| 23 | 0 | -1.3E-04 | -1.62E-06 | -5.11E-07 | 9.25E-09 |
| 24 | 0 | 3.74E-04 | 1.65E-05 | -1.96E-06 | 4.59E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.899 | mm | 0.0276 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 12.76 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 33.696 | mm | 0.135 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
