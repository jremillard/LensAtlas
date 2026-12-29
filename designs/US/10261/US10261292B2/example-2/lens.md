# Zoom lens, 19 elements, 71.8 to 171 mm, f/4.52 to 5.88

- lens: US10261292B2/example-2
- source: US10261292B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.8 to 171
- f_number: 4.52 to 5.88
- half_field_deg: 16.75 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical device, and
method for producing variable power optical system". It has 19 elements and 3 aspheric surfaces. The
focal length is 71.8 to 171 mm at f/4.52 to 5.88, with a half field of 16.75 to 7.05 degrees. The
table gives 3 positions.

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
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d13 | d18 | d33 |
|---|---|---|---|---|---|---|
| 1 | 71.8 | 4.52 | 16.75 | 3.5 | 51.25 | 47.242477 |
| 2 | 105 | 4.97 | not given | 16.52 | 29.9 | 55.558126 |
| 3 | 171 | 5.88 | 7.05 | 28.62 | 2.92 | 70.39703 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.5 | 2.36 | 1.5168 / 63.88 | element 1 |
| 2 | 32 | 0.19 | 1.56093 / 36.64 | element 2 |
| 3 | 28.59 | 12.39 | air | asphere |
| 4 | 45.02 | 6 | 1.80518 / 25.45 | element 3 |
| 5 | 112.67 | 5.97 | air |  |
| 6 | -95.82 | 0.19 | 1.56093 / 36.64 | element 4, asphere |
| 7 | -94.75 | 1.68 | 1.801 / 34.92 | element 5 |
| 8 | 191.76 | 2.3 | air |  |
| 9 | 64.36 | 6.73 | 1.62299 / 58.12 | element 6, asphere |
| 10 | -121.25 | 0.1 | air |  |
| 11 | 97.56 | 1.77 | 1.79504 / 28.69 | element 7 |
| 12 | 32.56 | 7.21 | 1.56883 / 56 | element 8 |
| 13 | -431.72 | d13 | air |  |
| 14 | -176.72 | 1.45 | 1.6968 / 55.52 | element 9 |
| 15 | 47.36 | 4.5 | 1.80809 / 22.74 | element 10 |
| 16 | 123.31 | 1.8 | air |  |
| 17 | -114.5 | 1.45 | 1.59319 / 67.9 | element 11 |
| 18 | 125.8 | d18 | air |  |
| 19 | infinity | 1.5 | air | stop |
| 20 | 51.24 | 4 | 1.49782 / 82.57 | element 12 |
| 21 | -101.77 | 0.1 | air |  |
| 22 | 48.37 | 5 | 1.49782 / 82.57 | element 13 |
| 23 | -69 | 1.41 | 1.902 / 25.26 | element 14 |
| 24 | 261.08 | 19.91 | air |  |
| 25 | 70.21 | 4.5 | 1.902 / 25.26 | element 15 |
| 26 | -42.61 | 1.5 | 1.741 / 52.76 | element 16 |
| 27 | 140.69 | 3.55 | air |  |
| 28 | -218.41 | 1.5 | 2.00069 / 25.46 | element 17 |
| 29 | 42.18 | 2.67 | air |  |
| 30 | 61.25 | 4.5 | 1.85026 / 32.35 | element 18 |
| 31 | -89.36 | 9.97 | air |  |
| 32 | -27.54 | 1.41 | 1.79504 / 28.69 | element 19 |
| 33 | -52.33 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.78394E-06 | 3.8349E-10 | 1.24228E-12 | -6.16341E-16 |
| 6 | -1 | 5.42957E-08 | -1.08796E-09 | 2.99096E-12 | -2.98655E-15 |
| 9 | -1 | -4.04698E-07 | 6.63868E-10 | -1.71365E-12 | 1.67413E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.8 | mm | 0.287 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47.26 | mm | 0.189 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.75 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.59 | mm | 0.222 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 171 | mm | 0.684 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.46 | mm | 0.282 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.05 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 21.6 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- Field: the plots of the patent are labelled up to this height for every position.
