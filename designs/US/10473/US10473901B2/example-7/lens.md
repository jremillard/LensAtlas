# Zoom lens, 20 elements, 24.77 to 67.86 mm, f/2.9

- lens: US10473901B2/example-7
- source: US10473901B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.77 to 67.86
- f_number: 2.9
- half_field_deg: 42.4 to 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 20 elements
and 4 aspheric surfaces. The focal length is 24.77 to 67.86 mm at f/2.9, with a half field of 42.4
to 17.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d17 | d28 | d35 | d38 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.77 | 2.9 | 42.4 | 49.068 | 3.346 | 19.428 | 1.5 | 39.982 |
| 2 | 47.5 | 2.9 | 23.9 | 12.647 | 19.816 | 10.413 | 10.465 | 39.983 |
| 3 | 67.86 | 2.9 | 17.2 | 1.8 | 33.635 | 3.291 | 17.538 | 40.044 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.89691 | 2.9 | 1.74389 / 49.5 | element 1 |
| 2 | 29.88191 | 12.307 | air | asphere |
| 3 | -998.95016 | 0.38 | 1.56093 / 36.6 | element 2, asphere |
| 4 | -380 | 2.1 | 1.755 / 52.3 | element 3 |
| 5 | 54.41504 | 0.2 | air |  |
| 6 | 48.25639 | 5.777 | 1.902 / 25.3 | element 4 |
| 7 | 111.71017 | d7 | air |  |
| 8 | 75.52522 | 4.5 | 1.75 / 53 | element 5 |
| 9 | 599.23665 | 3.427 | air |  |
| 10 | 65.44832 | 4.5 | 1.755 / 52.3 | element 6 |
| 11 | -536.13486 | 0.864 | air |  |
| 12 | -161.64034 | 1.55 | 1.902 / 25.3 | element 7 |
| 13 | 48.6 | 1.455 | air |  |
| 14 | 77.92408 | 4.65 | 1.7725 / 49.6 | element 8 |
| 15 | -199.82321 | 7.785 | air |  |
| 16 | 59.54554 | 5.676 | 1.816 / 46.6 | element 9 |
| 17 | -305.53264 | d17 | air |  |
| 18 | infinity | 2 | air | stop |
| 19 | -140 | 1.2 | 1.7725 / 49.6 | element 10 |
| 20 | 34.07853 | 4.022 | air |  |
| 21 | -34 | 1.2 | 1.72916 / 54.6 | element 11 |
| 22 | -47.36695 | 0.1 | air |  |
| 23 | 60.05931 | 3.182 | 1.84666 / 23.8 | element 12 |
| 24 | -160.47286 | 0.999 | air |  |
| 25 | -266.9018 | 1.1 | 1.7725 / 49.6 | element 13, asphere |
| 26 | 80.68524 | 0.78 | air |  |
| 27 | 68.16544 | 1.736 | 1.84666 / 23.8 | element 14 |
| 28 | 100 | d28 | air |  |
| 29 | 300.52804 | 4.082 | 1.55332 / 71.7 | element 15, asphere |
| 30 | -61.39111 | 0.1 | air |  |
| 31 | 178.1499 | 4.513 | 1.603 / 65.4 | element 16 |
| 32 | -65.35343 | 0.2 | air |  |
| 33 | 142.59265 | 7.934 | 1.6516 / 58.6 | element 17 |
| 34 | -28.88978 | 1.4 | 1.902 / 29.1 | element 18 |
| 35 | 300 | d35 | air |  |
| 36 | 137.0316 | 1.4 | 1.83 / 37 | element 19 |
| 37 | 64.66324 | 3.65 | 1.59319 / 67.9 | element 20 |
| 38 | 735 | d38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.9547 | 5.69885E-06 | -1.82979E-09 | 8.49633E-13 |
| 3 | -15 | -6.77491E-07 | -2.49807E-10 | 0 |
| 25 | -20 | 3.06942E-07 | -6.70956E-10 | 0 |
| 29 | 4.8695 | -6.89526E-07 | 2.25877E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.77 | mm | 0.0991 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.982 | mm | 0.16 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.4 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 47.5 | mm | 0.19 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.983 | mm | 0.16 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 67.86 | mm | 0.271 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.044 | mm | 0.16 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
