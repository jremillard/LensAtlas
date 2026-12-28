# Zoom lens, 15 elements, 10.3 to 67.9 mm, f/3.64 to 5.81

- lens: US10451858B2/table-2
- source: US10451858B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 67.9
- f_number: 3.64 to 5.81
- half_field_deg: 39.74 to 6.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 15 elements and 3 aspheric surfaces. The focal length
is 10.3 to 67.9 mm at f/3.64 to 5.81, with a half field of 39.74 to 6.57 degrees. The table gives 3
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
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.29976 | 3.64 | 39.73502 | 1.8 | 25.02141 | 4.80996 | 5.25391 | 13.250978 |
| 2 | 39.99987 | 5.06 | 10.92213 | 24.1811 | 7.23672 | 3.66893 | 21.84636 | 13.251483 |
| 3 | 67.89953 | 5.81 | 6.56887 | 32.41506 | 2.58202 | 5.14775 | 28.4037 | 13.251768 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.9435 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 57.9139 | 4.6578 | 1.6968 / 55.52 | element 2 |
| 3 | -430.8049 | 0.1 | air |  |
| 4 | 49.1887 | 3.5211 | 1.6968 / 55.52 | element 3 |
| 5 | 158.0589 | d5 | air |  |
| 6 | 504.4641 | 0.08 | 1.56093 / 36.64 | element 4, asphere |
| 7 | 234.1101 | 1 | 1.83481 / 42.73 | element 5 |
| 8 | 9.4881 | 5.5305 | air |  |
| 9 | -17.0787 | 0.9276 | 1.741 / 52.76 | element 6 |
| 10 | -1027.3916 | 1.0145 | air |  |
| 11 | 34.5727 | 2.6835 | 1.80809 / 22.74 | element 7 |
| 12 | -53.1261 | d12 | air |  |
| 13 | 24.3966 | 1.653 | 1.58887 / 61.13 | element 8, asphere |
| 14 | 296.0192 | d14 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | 17.396 | 0.9 | 1.883 / 40.66 | element 9 |
| 17 | 11 | 2.8505 | 1.49782 / 82.57 | element 10 |
| 18 | -48.0307 | 1.5 | air |  |
| 19 | 12.4669 | 2.838 | 1.48749 / 70.32 | element 11 |
| 20 | -14.1721 | 0.9 | 1.85108 / 40.12 | element 12 |
| 21 | -35.5823 | 0.1 | air | asphere |
| 22 | 19.0885 | 0.9 | 1.883 / 40.66 | element 13 |
| 23 | 7.1245 | 1.8774 | 1.62004 / 36.4 | element 14 |
| 24 | 8.9496 | d24 | air |  |
| 25 | -30 | 3.65 | 1.6968 / 55.52 | element 15 |
| 26 | -19.7882 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -2.9998 | 2.80199E-05 | -2.77907E-07 | 2.2472E-09 | -8.56636E-12 |
| 13 | 0.7623 | -2.39838E-05 | -7.89804E-08 | 2.79454E-09 | 0 |
| 21 | -1.1893 | -9.56775E-06 | -6.24519E-07 | 1.01416E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.29976 | mm | 0.0412 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.25085 | mm | 0.053 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.73502 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 39.99987 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.25085 | mm | 0.053 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.92213 deg, position 2 | 8 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 67.89953 | mm | 0.272 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.25085 | mm | 0.053 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.56887 deg, position 3 | 8 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
