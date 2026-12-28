# Zoom lens, 9 elements, 5.83 to 28.99 mm, f/2.84 to 4.16

- lens: US7471453B2/embodiment-5
- source: US7471453B2
- example: Embodiment 5, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.83 to 28.99
- f_number: 2.84 to 4.16
- half_field_deg: 33.05 to 7.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 4 aspheric surfaces. The focal length is 5.83 to 28.99 mm at f/2.84 to 4.16,
with a half field of 33.05 to 7.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.83 | 2.84 | 33.05 | 0.8 | 28.037 | 3.211 | 4.2 | 1.092412 |
| 2 | 11.59 | 3.24 | 17.58 | 9.981 | 15.627 | 6.211 | 4.422 | 1.054979 |
| 3 | 28.99 | 4.16 | 7.3 | 17.251 | 0.687 | 13.852 | 4.458 | 1.09743 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.342 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 24.108 | 9.041 | air |  |
| 3 | infinity | 21.999 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 26.664 | 3.694 | 1.72916 / 54.7 | element 2 |
| 6 | -3977.414 | d6 | air |  |
| 7 | 20.695 | 1 | 1.8061 / 33.3 | element 3 |
| 8 | 8.587 | 4.296 | air |  |
| 9 | -32.379 | 0.8 | 1.66547 / 55.2 | element 4, asphere |
| 10 | 15.056 | 0.792 | air | asphere |
| 11 | 14.436 | 2.3 | 1.84666 / 23.8 | element 5 |
| 12 | 80.361 | d12 | air |  |
| 13 | infinity | 0.9 | air | stop |
| 14 | 7.837 | 1.8 | 1.72916 / 54.7 | element 6 |
| 15 | 78.733 | 1.619 | air |  |
| 16 | 9.314 | 1.9 | 1.66547 / 55.2 | element 7, asphere |
| 17 | 3273.257 | 0.7 | 1.84666 / 23.8 | element 8 |
| 18 | 5.67 | d18 | air |  |
| 19 | 8.483 | 2.15 | 1.8047 / 41 | element 9, asphere |
| 20 | 18.884 | d20 | air |  |
| 21 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -2.55E-04 | 9.37E-06 | -1.24E-07 | 5.37E-10 |
| 10 | 0 | -2.12E-04 | 9.18E-06 | -8.61E-08 | -9.73E-12 |
| 16 | 0 | -3.65E-04 | -1.1E-05 | -1.72E-07 | 4.51E-09 |
| 19 | 0 | -5.61E-05 | 2.15E-06 | -7.85E-08 | 1.23E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.83 | mm | 0.0233 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 11.59 | mm | 0.0464 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 28.99 | mm | 0.116 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
