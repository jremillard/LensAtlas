# Zoom lens, 11 elements, 14.28 to 41.159 mm, f/3.57 to 5.78

- lens: US8582212B2/example-2-2
- source: US8582212B2
- example: Example 2-2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.159
- f_number: 3.57 to 5.78
- half_field_deg: 40.81 to 14.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging apparatus incorporating
the same". It has 11 elements and 3 aspheric surfaces. The focal length is 14.28 to 41.159 mm at
f/3.57 to 5.78, with a half field of 40.81 to 14.86 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.57 | 40.81 | 31.652 | 3.576 | 3.08 |
| 2 | 24.22 | 4.59 | 24.895 | 16.183 | 2.148 | 19.978 |
| 3 | 41.159 | 5.78 | 14.86 | 1.06 | 9.91 | 27.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1152.787 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 16.501 | 2.116 | air |  |
| 3 | 32.509 | 2 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 15.856 | 6.883 | air | asphere |
| 5 | 28.166 | 2.73 | 1.84666 / 23.78 | element 3 |
| 6 | 62.914 | d6 | air |  |
| 7 | 40.635 | 2.31 | 1.883 / 40.76 | element 4 |
| 8 | -125.587 | 4.748 | air |  |
| 9 | infinity | 0.53 | air | stop |
| 10 | 13.681 | 3.395 | 1.497 / 81.54 | element 5 |
| 11 | -49.367 | 1.035 | 1.91082 / 35.25 | element 6 |
| 12 | 19.152 | 6.447 | air |  |
| 13 | 24.97 | 2.013 | 1.58267 / 46.42 | element 7 |
| 14 | 11.093 | 5.178 | 1.497 / 81.54 | element 8 |
| 15 | -24.504 | d15 | air | asphere |
| 16 | -19.566 | 2.012 | 1.8081 / 22.76 | element 9 |
| 17 | -14.844 | 2.843 | air |  |
| 18 | -14.665 | 1 | 1.834 / 37.16 | element 10 |
| 19 | -42.193 | d19 | air |  |
| 20 | 119.278 | 2.297 | 1.7859 / 44.2 | element 11 |
| 21 | -141.669 | 11.3 | air |  |
| 22 | infinity | 4 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.9559E-05 | -1.3717E-07 | 4.9357E-10 | 0 |
| 4 | -2.7825 | 1.0523E-04 | -4.1784E-07 | 1.2064E-09 | -2.9471E-12 |
| 15 | -0.7648 | 2.9298E-05 | -4.1055E-08 | 2.0913E-09 | -1.4188E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.739 | mm | 0.059 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.81 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24.22 | mm | 0.0969 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.739 | mm | 0.059 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 41.159 | mm | 0.165 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.742 | mm | 0.059 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
