# Zoom lens, 6 elements, 5.15 to 19.36 mm, f/2.99 to 6.42

- lens: US8405918B2/embodiment-1
- source: US8405918B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 19.36
- f_number: 2.99 to 6.42
- half_field_deg: 39.08 to 11.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 6 aspheric surfaces. The focal length is 5.15 to 19.36 mm at f/2.99 to 6.42, with a half field
of 39.08 to 11.16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.99 | 39.08 | 14.548 | 4.094 | 2.747 |
| 2 | 9.78 | 4.11 | 21.76 | 5.797 | 8.954 | 2.51 |
| 3 | 19.36 | 6.42 | 11.16 | 0.9 | 18.329 | 2.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -86.8225 | 0.6 | 1.618 / 63.4 | element 1 |
| 2 | 6.4588 | 2.114 | air |  |
| 3 | 12.7875 | 1.52 | 1.63219 / 23 | element 2, asphere |
| 4 | 26 | d4 | air | asphere |
| 5 | infinity | -0.3 | air | stop |
| 6 | 5.0186 | 2.722 | 1.88047 / 40.1 | element 3 |
| 7 | -5.2745 | 0.532 | 1.76182 / 26.6 | element 4 |
| 8 | 5.708 | 0.622 | air |  |
| 9 | 8.6863 | 0.9 | 1.5247 / 56.2 | element 5, asphere |
| 10 | 7.7379 | d10 | air | asphere |
| 11 | 20.4331 | 1.6 | 1.5247 / 56.2 | element 6, asphere |
| 12 | -12.9366 | d12 | air | asphere |
| 13 | infinity | 0.1 | 1.45847 / 67.8 |  |
| 14 | infinity | 0 | air |  |
| 15 | infinity | 0.5 | 1.56883 / 56 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -6.1E-05 | -1.1E-05 | 4.207698E-07 | -6.180496E-09 |
| 4 | -1 | -3.35546E-04 | -1.1E-05 | 4.101066E-07 | -9.272325E-09 |
| 9 | -1 | -7.95692E-03 | -7.76325E-04 | 9.3E-05 | -1E-05 |
| 10 | -1 | -3.85866E-03 | -3.58236E-04 | 8.7E-05 | -3E-06 |
| 11 | -1 | 1.06443E-03 | -1.60388E-04 | 9E-06 | -1.805444E-07 |
| 12 | -1 | 2.03564E-03 | -2.36486E-04 | 1.3E-05 | -2.477782E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.08 deg, position 1 | 0 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.78 | mm | 0.0391 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.36 | mm | 0.0774 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
