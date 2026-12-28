# Zoom lens, 7 elements, 5.15 to 19.4 mm, f/2.82 to 6.07

- lens: US7920334B2/table-1
- source: US7920334B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 19.4
- f_number: 2.82 to 6.07
- half_field_deg: 38.51 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus and method for
zooming the same". It has 7 elements and 2 aspheric surfaces. The focal length is 5.15 to 19.4 mm at
f/2.82 to 6.07, with a half field of 38.51 to 11.3 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.82 | 38.51 | 14.15193 | 4.92724 | 0.599866 |
| 2 | 9.3 | 3.76 | 22.97 | 6.09446 | 9.39004 | 0.59972 |
| 3 | 19.4 | 6.07 | 11.3 | 0.88877 | 20.2513 | 0.599142 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.6817 | 1.2 | 1.80139 / 45.46 | element 1 |
| 2 | 4.6546 | 2.45 | air | asphere |
| 3 | 9.4043 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 21.4805 | d4 | air |  |
| 5 | infinity | -0.4 | air | stop |
| 6 | 5.9519 | 1.4 | 1.79112 / 45.21 | element 3, asphere |
| 7 | 46.7559 | 0.1 | air |  |
| 8 | 5.329 | 1.55 | 1.71999 / 50.24 | element 4 |
| 9 | -6438.2656 | 0.4 | 2.0033 / 28.27 | element 5 |
| 10 | 3.6201 | 0.6 | air |  |
| 11 | 19.9676 | 1.35 | 1.48749 / 70.45 | element 6 |
| 12 | -11.7764 | d12 | air |  |
| 13 | 15.6366 | 1.45 | 1.603 / 65.47 | element 7 |
| 14 | -160.2862 | 2.14786 | air |  |
| 15 | infinity | 0.25 | 1.5168 / 64.12 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8643 | 2.1881E-04 | 4.5965E-06 | -1.606E-07 | 2.5421E-09 |
| 6 | -0.3971 | -2.7304E-05 | 2.2603E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.51 deg, position 1 | 3.9 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.4 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
