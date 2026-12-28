# Zoom lens, 6 elements, 3.7 to 10.5 mm, f/3.6 to 6.2

- lens: US8416508B2/table-1
- source: US8416508B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 10.5
- f_number: 3.6 to 6.2
- half_field_deg: 46.7 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Imaging device". It has 6 elements and 10 aspheric
surfaces. The focal length is 3.7 to 10.5 mm at f/3.6 to 6.2, with a half field of 46.7 to 15.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.7 | 3.6 | 46.7 | 7.844 | 1.925 | 3.034 | -0.002633 |
| 2 | 6.2 | 4.7 | 26.8 | 3.882 | 5.235 | 3.686 | -0.004996 |
| 3 | 10.5 | 6.2 | 15.5 | 0.399 | 1.511 | 10.893 | -0.008004 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -98.451 | 0.5 | 1.8042 / 46.5 | element 1 |
| 2 | 5.41 | 0.75 | air |  |
| 3 | infinity | 4.27 | 1.744 / 44.9 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | -161.191 | 0.5 | 1.54358 / 55.7 | element 2, asphere |
| 6 | 4.317 | 0.18 | air | asphere |
| 7 | 4.266 | 1.17 | 1.60641 / 27.2 | element 3, asphere |
| 8 | 29.231 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 3.644 | 2 | 1.4971 / 81.6 | element 4, asphere |
| 11 | -4.88 | 0.68 | air | asphere |
| 12 | 229.861 | 0.6 | 1.60641 / 27.2 | element 5, asphere |
| 13 | 3.973 | d13 | air | asphere |
| 14 | 18.616 | 1.04 | 1.54358 / 55.7 | element 6, asphere |
| 15 | -48.041 | d15 | air | asphere |
| 16 | infinity | 4 | 1.744 / 44.9 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.445 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.22E-04 | 7.494E-04 | -3.556E-05 |
| 6 | 0 | -8.9E-03 | 1.065E-03 | 1.783E-04 |
| 7 | 0 | -8.024E-03 | -5.216E-05 | 1.562E-04 |
| 8 | 0 | -6.41E-04 | -3.196E-04 | 0 |
| 10 | 0 | -2.452E-03 | -1.878E-04 | -4.828E-05 |
| 11 | 0 | 6.138E-03 | -9.375E-04 | 4.318E-05 |
| 12 | 0 | 1.29E-03 | -9.876E-05 | -1.281E-05 |
| 13 | 0 | -1.409E-04 | 1.214E-03 | -9.921E-05 |
| 14 | 0 | -1.135E-04 | -1.085E-04 | 1.058E-05 |
| 15 | 0 | -3.201E-04 | -1.047E-04 | 6.83E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.7 deg, position 1 | 2.86 | mm | 0.0572 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 6.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.8 deg, position 2 | 2.86 | mm | 0.0572 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 10.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.5 deg, position 3 | 2.86 | mm | 0.0572 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
