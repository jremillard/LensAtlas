# Zoom lens, 10 elements, 4.291 to 19.676 mm, f/3.67 to 5.66

- lens: US8125561B2/example-2
- source: US8125561B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.291 to 19.676
- f_number: 3.67 to 5.66
- half_field_deg: 37.33 to 8.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zooming optical system and electronic image
pickup apparatus using the same". It has 10 elements and 12 aspheric surfaces. The focal length is
4.291 to 19.676 mm at f/3.67 to 5.66, with a half field of 37.33 to 8.01 degrees. The table gives 3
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
| 1 | 4.29104 | 3.6672 | 37.33 | 0.20025 | 5.06826 | 3.6468 | 0.87034 | 0.92227 |
| 2 | 9.18774 | 4.968 | 16.985 | 2.50695 | 2.76199 | 1.72771 | 1.00172 | 2.70887 |
| 3 | 19.6756 | 5.6583 | 8.01 | 5.17188 | 0.1 | 0.8 | 0.71512 | 3.92227 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 86.1593 | 0.6 | 1.82918 / 24.06 | element 1 |
| 3 | 9.3401 | 1.2513 | air | asphere |
| 4 | infinity | 6 | 1.91048 / 31.32 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 8.6947 | 1.8017 | 1.59412 / 67.02 | element 2, asphere |
| 7 | -8.4514 | d7 | air | asphere |
| 8 | -7.949 | 0.6 | 1.74678 / 49.34 | element 3, asphere |
| 9 | 2.4887 | 0.2419 | air | asphere |
| 10 | 3.0988 | 0.9389 | 1.63895 / 23.27 | element 4, asphere |
| 11 | 12.0059 | d11 | air | asphere |
| 12 | 8.7468 | 0.6483 | 1.53296 / 55.69 | element 5, asphere |
| 13 | infinity | 0.2 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 3.486 | 2.077 | 1.53296 / 55.69 | element 6, asphere |
| 16 | -10.2026 | 0.3228 | air | asphere |
| 17 | 21.4092 | 1.2904 | 1.49846 / 81.54 | element 7 |
| 18 | -3.7739 | 2.2943 | 1.82918 / 24.06 | element 8 |
| 19 | -238.8563 | d19 | air | asphere |
| 20 | -4.2982 | 0.5 | 1.83945 / 42.71 | element 9 |
| 21 | 10.1628 | d21 | air |  |
| 22 | -321.3296 | 2.0241 | 1.53296 / 55.69 | element 10 |
| 23 | -3.1786 | 0 | air | asphere |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.3 | 1.51825 / 64.14 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -2.8669 | 1.0237E-03 | -3.8692E-06 | 0 |
| 6 | -1.6136 | 3.5721E-04 | -3.5344E-06 | 0 |
| 7 | -0.2595 | 5.6024E-04 | -2.3892E-06 | 0 |
| 8 | 4.1179 | 1.1486E-03 | -1.798E-04 | 2.9249E-05 |
| 9 | -3.2055 | 9.649E-03 | -3.9387E-04 | -1.5704E-04 |
| 10 | -2.7902 | -1.1654E-03 | 2.2599E-03 | -2.7782E-04 |
| 11 | 8.6884 | -3.5925E-03 | 6.0791E-04 | 7.0546E-05 |
| 12 | -0.0187 | -4.1281E-04 | -1.204E-05 | 0 |
| 15 | -0.8674 | 1.2723E-03 | 3.4361E-05 | -9.3243E-06 |
| 16 | -1.3538 | 1.4617E-04 | -1.6684E-04 | 2.9198E-06 |
| 19 | -10 | 7.0989E-03 | 7.4291E-04 | 2.0211E-04 |
| 23 | -4.1125 | -3.3921E-03 | 5.9579E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.29104 | mm | 0.0172 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.79241 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.33 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.18774 | mm | 0.0368 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.79241 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 19.6756 | mm | 0.0787 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.79241 | mm | 0.00984 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 0.800047): one BF (0.79241) printed for all positions; the
  table gives 0.800 here.
- Index: the patent says that the index is at the d line, but 8 of the 9 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For example,
  1.49846 is the glass or plastic with 1.49700 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
