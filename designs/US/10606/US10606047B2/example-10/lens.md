# Zoom lens, 19 elements, 16.4 to 34 mm, f/2.86 to 2.87

- lens: US10606047B2/example-10
- source: US10606047B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.86 to 2.87
- half_field_deg: 53.9 to 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 19 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.86 to 2.87, with a half field of
53.9 to 30.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d26 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.86 | 53.9 | 25.6 | 3 | 12 | 28.48 |
| 2 | 23.5 | 2.87 | 40.4 | 11.684 | 11.142 | 6.756 | 35.847 |
| 3 | 34 | 2.87 | 30.1 | 2 | 15.251 | 1.2 | 51.082 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.36523 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.79076 | 12.08 | air | asphere |
| 3 | -168.11497 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 102.22883 | 2.549 | air |  |
| 5 | -153.79234 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 54.95054 | 1.2 | air |  |
| 7 | 49.28856 | 5.114 | 1.7552 / 27.6 | element 4 |
| 8 | -214.2926 | d8 | air |  |
| 9 | 48.24357 | 3.936 | 1.64769 / 33.7 | element 5 |
| 10 | -231.49667 | 0.1 | air |  |
| 11 | 54.48877 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 20.36996 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 71.07354 | 5.713 | air |  |
| 14 | 50.70089 | 6.202 | 1.497 / 81.7 | element 8 |
| 15 | -35.23054 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -52.85379 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -42.64729 | 1.3 | 1.90366 / 31.3 | element 10 |
| 19 | 144.8777 | 0.1 | air |  |
| 20 | 79.01871 | 3.987 | 1.84666 / 23.8 | element 11 |
| 21 | -53.45918 | 2 | air |  |
| 22 | -59.87966 | 1.3 | 1.804 / 46.6 | element 12 |
| 23 | 32.0579 | 3.858 | 1.80518 / 25.4 | element 13 |
| 24 | 262.22395 | 1 | air | asphere |
| 25 | 305.22046 | 1.2 | 1.84666 / 23.8 | element 14 |
| 26 | 142.86447 | d26 | air |  |
| 27 | 32.2908 | 7.434 | 1.497 / 81.7 | element 15 |
| 28 | -47.77121 | 0.1 | air |  |
| 29 | 46.0206 | 8.089 | 1.497 / 81.7 | element 16 |
| 30 | -28 | 1.5 | 1.7495 / 35.2 | element 17 |
| 31 | 155.18418 | 0.5 | air |  |
| 32 | 64.16805 | 6.127 | 1.497 / 81.7 | element 18 |
| 33 | -60 | 2 | 1.8061 / 41 | element 19 |
| 34 | 683.11096 | d34 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.98429E-06 | -2.63184E-09 | -4.14768E-12 | 7.4436E-15 |
| 2 | -1 | 1.01727E-05 | -3.85488E-09 | 9.89275E-11 | -3.32301E-13 |
| 3 | 0 | -2.57886E-06 | 7.52581E-10 | 3.57367E-11 | -1.88585E-13 |
| 24 | 0 | -1.77103E-06 | 3.37823E-10 | 8.8276E-12 | -1.5834E-14 |
| 34 | 0 | 1.50115E-05 | 7.78737E-09 | 7.83699E-12 | 3.12873E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 28.48 | mm | 0.114 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.9 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.847 | mm | 0.143 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.082 | mm | 0.204 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
