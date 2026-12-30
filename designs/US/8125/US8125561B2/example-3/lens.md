# Zoom lens, 10 elements, 4.426 to 20.227 mm, f/3.39 to 5.41

- lens: US8125561B2/example-3
- source: US8125561B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.426 to 20.227
- f_number: 3.39 to 5.41
- half_field_deg: 36.34 to 7.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zooming optical system and electronic image
pickup apparatus using the same". It has 10 elements and 12 aspheric surfaces. The focal length is
4.426 to 20.227 mm at f/3.39 to 5.41, with a half field of 36.34 to 7.78 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d7 | d11 | d14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.42584 | 3.3867 | 36.34 | 0.28461 | 5.30561 | 3.45787 | 3.30612 | 0.80942 |
| 2 | 9.46439 | 4.532 | 16.445 | 2.77053 | 2.82303 | 1.56268 | 3.6832 | 2.32179 |
| 3 | 20.22743 | 5.4128 | 7.78 | 5.45705 | 0.12812 | 0.5 | 3.27474 | 3.80942 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 86.9809 | 0.6 | 1.82918 / 24.06 | element 1 |
| 3 | 8.5753 | 1.2744 | air | asphere |
| 4 | infinity | 6.1 | 1.91048 / 31.32 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 7.5216 | 1.7869 | 1.59412 / 67.02 | element 2, asphere |
| 7 | -10.156 | d7 | air | asphere |
| 8 | -7.2687 | 0.6 | 1.69661 / 53.21 | element 3, asphere |
| 9 | 2.67 | 0.2613 | air | asphere |
| 10 | 3.3209 | 0.9348 | 1.63895 / 23.27 | element 4, asphere |
| 11 | 10.2543 | d11 | air | asphere |
| 12 | 10.6592 | 0.6419 | 1.53296 / 55.69 | element 5, asphere |
| 13 | infinity | 0.2 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 3.1262 | 1.8948 | 1.53296 / 55.69 | element 6, asphere |
| 16 | -16.4049 | 0.1744 | air | asphere |
| 17 | 16.4713 | 0.963 | 1.49846 / 81.54 | element 7 |
| 18 | -6.3526 | 0.5 | 1.82918 / 24.06 | element 8 |
| 19 | 10.4286 | d19 | air | asphere |
| 20 | -3.0406 | 0.5 | 1.83945 / 42.71 | element 9 |
| 21 | -11.1234 | d21 | air |  |
| 22 | -66.6824 | 1.8992 | 1.53296 / 55.69 | element 10 |
| 23 | -2.9552 | 0 | air | asphere |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.3 | 1.51825 / 64.14 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.9371 | 5.5247E-04 | 0 | 0 | 0 |
| 6 | -1.4941 | 1.1818E-04 | 0 | 0 | 0 |
| 7 | -0.7572 | 2.4976E-04 | 0 | 0 | 0 |
| 8 | 3.9299 | -3.7667E-04 | 3.4821E-04 | 0 | 0 |
| 9 | -2.3587 | 4.0993E-03 | -6.3075E-04 | 0 | 0 |
| 10 | -3.5865 | 8.6669E-03 | -1.8716E-04 | 0 | 0 |
| 11 | -3.9549 | 9.2972E-04 | 9.4486E-04 | 0 | 0 |
| 12 | -1.0261 | -3.6334E-04 | 0 | 0 | 0 |
| 15 | -0.6743 | 1.9383E-03 | 1.282E-04 | 0 | 0 |
| 16 | 1.1097 | -6.2873E-04 | 0 | 0 | 0 |
| 19 | 3.7194 | 7.5159E-03 | 5.3685E-04 | 1.763E-04 | 2.6154E-05 |
| 23 | -4.8434 | -3.4168E-03 | 7.8407E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42584 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.79556 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.34 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.46439 | mm | 0.0379 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.79556 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 20.22743 | mm | 0.0809 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.79556 | mm | 0.0101 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 0.789074): one BF (0.79556) printed for all positions; the
  table gives 0.789.
- **Doubtful value** `bf_3` (calculated 0.771995): one BF printed for all positions; the table gives
  0.772.
- Index: the patent says that the index is at the d line, but 8 of the 9 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For example,
  1.49846 is the glass or plastic with 1.49700 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
