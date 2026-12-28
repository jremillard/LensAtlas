# Zoom lens, 20 elements, 24.77 to 67.85 mm, f/2.9

- lens: US10473901B2/example-8
- source: US10473901B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.77 to 67.85
- f_number: 2.9
- half_field_deg: 42.4 to 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 20 elements
and 4 aspheric surfaces. The focal length is 24.77 to 67.85 mm at f/2.9, with a half field of 42.4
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
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d18 | d29 | d36 | d39 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.77 | 2.9 | 42.4 | 49.018 | 3.2 | 18.873 | 1.5 | 40.016 |
| 2 | 47.5 | 2.9 | 24 | 12.518 | 18.355 | 9.373 | 10.95 | 40.02 |
| 3 | 67.85 | 2.9 | 17.2 | 1.8 | 30.7 | 1.9 | 18.413 | 40.085 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.22378 | 2.9 | 1.74389 / 49.5 | element 1 |
| 2 | 29.77139 | 12.208 | air | asphere |
| 3 | -2272.734 | 0.38 | 1.56093 / 36.6 | element 2, asphere |
| 4 | -400 | 2.1 | 1.755 / 52.3 | element 3 |
| 5 | 59.96509 | 0.2 | air |  |
| 6 | 50.35816 | 7 | 1.902 / 25.3 | element 4 |
| 7 | 111.56759 | d7 | air |  |
| 8 | infinity | 0.2 | air |  |
| 9 | 82.35931 | 3.1 | 1.75 / 51 | element 5 |
| 10 | 869.55661 | 3.243 | air |  |
| 11 | 65.7066 | 4.15 | 1.7725 / 49.6 | element 6 |
| 12 | -400.15117 | 0.889 | air |  |
| 13 | -142.76803 | 1.55 | 1.902 / 25.3 | element 7 |
| 14 | 49.72103 | 1.379 | air |  |
| 15 | 78.21406 | 4 | 1.7725 / 49.6 | element 8 |
| 16 | -195.63433 | 7.835 | air |  |
| 17 | 58.26284 | 5.676 | 1.816 / 46.6 | element 9 |
| 18 | -346.07444 | d18 | air |  |
| 19 | infinity | 2 | air | stop |
| 20 | -140 | 1.2 | 1.7725 / 49.6 | element 10 |
| 21 | 36.40792 | 4.11 | air |  |
| 22 | -39.80791 | 1.2 | 1.72916 / 54.7 | element 11 |
| 23 | -59.45079 | 0.1 | air |  |
| 24 | 69.32659 | 3.085 | 1.84666 / 23.8 | element 12 |
| 25 | -134.48153 | 0.93 | air |  |
| 26 | -251.99331 | 1.1 | 1.7725 / 49.6 | element 13, asphere |
| 27 | 63.185 | 0.868 | air |  |
| 28 | 59.71324 | 2.131 | 1.86 / 24.2 | element 14 |
| 29 | 100 | d29 | air |  |
| 30 | -900 | 3.663 | 1.55332 / 71.7 | element 15, asphere |
| 31 | -54.1844 | 0.1 | air |  |
| 32 | 84.94639 | 5.806 | 1.603 / 65.5 | element 16 |
| 33 | -60.43832 | 0.2 | air |  |
| 34 | 278.20778 | 6.81 | 1.6516 / 58.5 | element 17 |
| 35 | -32.56689 | 1.4 | 1.902 / 28.5 | element 18 |
| 36 | 191.68646 | d36 | air |  |
| 37 | 132.64391 | 1.4 | 1.83 / 34 | element 19 |
| 38 | 61.28313 | 3.734 | 1.59319 / 67.9 | element 20 |
| 39 | 735 | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.384 | 2.66465E-06 | -1.34312E-10 | -5.72743E-14 |
| 3 | 2.5 | -9.48227E-07 | -3.38888E-10 | 0 |
| 26 | -29 | 3.11252E-07 | -7.78416E-10 | 0 |
| 30 | -7 | -1.99894E-06 | 1.27933E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.77 | mm | 0.0991 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.016 | mm | 0.16 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.4 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 47.5 | mm | 0.19 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.02 | mm | 0.16 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 67.85 | mm | 0.271 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.085 | mm | 0.16 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
