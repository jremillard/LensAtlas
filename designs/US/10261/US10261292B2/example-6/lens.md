# Zoom lens, 18 elements, 71.8 to 171 mm, f/4.5 to 5.79

- lens: US10261292B2/example-6
- source: US10261292B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.8 to 171
- f_number: 4.5 to 5.79
- half_field_deg: 16.75 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical device, and
method for producing variable power optical system". It has 18 elements and 3 aspheric surfaces. The
focal length is 71.8 to 171 mm at f/4.5 to 5.79, with a half field of 16.75 to 7.05 degrees. The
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
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d15 | d20 | d32 |
|---|---|---|---|---|---|---|
| 1 | 71.8 | 4.5 | 16.75 | 3.41 | 41.25 | 39.991384 |
| 2 | 105 | 5.02 | not given | 11.93 | 23.9 | 48.835723 |
| 3 | 171 | 5.79 | 7.05 | 21.27 | 1.45 | 61.971696 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.6 | 2.53 | 1.58913 / 61.22 | element 1 |
| 2 | 35.8 | 0.2 | 1.56093 / 36.78 | element 2 |
| 3 | 32.34 | 13.85 | air | asphere |
| 4 | 52.37 | 6 | 1.80518 / 25.45 | element 3 |
| 5 | 144.78 | 5.73 | air |  |
| 6 | -102.97 | 0.2 | 1.56093 / 36.78 | element 4, asphere |
| 7 | -101.81 | 1.8 | 1.801 / 34.92 | element 5 |
| 8 | 280.66 | 1.14 | air |  |
| 9 | 57.06 | 7 | 1.62299 / 58.12 | element 6, asphere |
| 10 | -203.38 | 0.1 | air |  |
| 11 | 110.95 | 1.84 | 1.79504 / 28.69 | element 7 |
| 12 | 33.46 | 9.27 | 1.5168 / 63.88 | element 8 |
| 13 | -307.44 | 0.1 | air |  |
| 14 | 105.46 | 3.57 | 1.67003 / 47.14 | element 9 |
| 15 | 266.5 | d15 | air |  |
| 16 | -107.44 | 1.45 | 1.6968 / 55.52 | element 10 |
| 17 | 28.18 | 4.03 | 1.80809 / 22.74 | element 11 |
| 18 | 55.52 | 3 | air |  |
| 19 | -97.19 | 1.45 | 1.62299 / 58.12 | element 12 |
| 20 | -1286.06 | d20 | air |  |
| 21 | infinity | 1.5 | air | stop |
| 22 | 139.85 | 3.23 | 1.49782 / 82.57 | element 13 |
| 23 | -81.58 | 0.1 | air |  |
| 24 | 40.98 | 6.05 | 1.49782 / 82.57 | element 14 |
| 25 | -86.02 | 1.41 | 1.902 / 25.28 | element 15 |
| 26 | -1151.85 | 38.13 | air |  |
| 27 | 369.17 | 3.73 | 1.7552 / 27.57 | element 16 |
| 28 | -93.42 | 4.11 | air |  |
| 29 | 86.11 | 3.02 | 1.5168 / 63.88 | element 17 |
| 30 | 203.6 | 2.98 | air |  |
| 31 | -33.74 | 1.41 | 1.7725 / 49.62 | element 18 |
| 32 | -564.45 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.74289E-06 | 2.00431E-10 | 5.51463E-13 | -4.96767E-16 |
| 6 | -1 | -3.26357E-08 | -1.38284E-10 | 4.82201E-13 | -5.68295E-16 |
| 9 | -1 | 1.19375E-07 | 1.02375E-10 | -1.3046E-13 | 6.50329E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.8 | mm | 0.287 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.96 | mm | 0.16 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.75 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.79 | mm | 0.195 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 171 | mm | 0.684 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.9 | mm | 0.248 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.05 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |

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
