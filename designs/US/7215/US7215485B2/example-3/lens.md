# Zoom lens, 12 elements, 3.33 to 31.57 mm

- lens: US7215485B2/example-3
- source: US7215485B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.33 to 31.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens for image capturing element". It
has 12 elements and 4 aspheric surfaces. The focal length is 3.33 to 31.57 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d12 | d14 | d21 | d28 |
|---|---|---|---|---|---|---|
| 1 | 3.33 | 0.6 | 18.77 | 8 | 0.82 | 1.18231 |
| 2 | 10.26 | 11.08 | 8.28 | 6.05 | 2.77 | 1.2041 |
| 3 | 31.57 | 17.37 | 2 | 6.45 | 2.37 | 1.20375 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.768 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 23.183 | 5.4 | 1.49700 / 81.6 | element 2 |
| 3 | -162.271 | 0.2 | air |  |
| 4 | 20.034 | 2.9 | 1.72916 / 54.7 | element 3 |
| 5 | 54.755 | d5 | air |  |
| 6 | 50.954 | 0.5 | 1.88300 / 40.8 | element 4 |
| 7 | 5.771 | 3.2 | air |  |
| 8 | -7.520 | 0.05 | 1.51313 / 53.1 | element 5, asphere |
| 9 | -7.645 | 0.75 | 1.69680 / 55.5 | element 6 |
| 10 | 11.949 | 0.1 | air |  |
| 11 | 12.887 | 1.6 | 1.84666 / 23.8 | element 7 |
| 12 | -21.792 | d12 | air |  |
| 13 | 29.932 | 1.7 | 1.68893 / 31.1 | element 8, asphere |
| 14 | -63.977 | d14 | air | asphere |
| 15 | -13.258 | 0.86 | 1.84666 / 23.8 | element 9 |
| 16 | 25.501 | 0.1 | air |  |
| 17 | 26.834 | 1.8 | 1.69680 / 55.5 | element 10 |
| 18 | -14.058 | 0.2 | air |  |
| 19 | 13.294 | 0.05 | 1.51313 / 53.1 | element 11, asphere |
| 20 | 12.672 | 2.75 | 1.58313 / 59.4 | element 12 |
| 21 | -12.672 | d21 | air |  |
| 22 | infinity | 0.2 | 1.54880 / 67.0 | prism, filter or cover glass |
| 23 | infinity | 0.75 | 1.51633 / 64.1 | prism, filter or cover glass |
| 24 | infinity | 0.45 | air |  |
| 25 | infinity | 13.3 | 1.51633 / 64.1 | prism, filter or cover glass |
| 26 | infinity | 0.45 | air |  |
| 27 | infinity | 0.7 | 1.51633 / 64.1 | prism, filter or cover glass |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -0.6526 | 3.5081E-05 | 4.9996E-05 | -1.2571E-05 | 1.2013E-06 | -4.2106E-08 |
| 13 | 0 | -6.113E-04 | 3.7626E-05 | -3.0371E-06 | 8.2534E-08 | 4.7303E-09 |
| 14 | 0 | -6.3477E-04 | 5.2897E-05 | -4.8141E-06 | 2.1498E-07 | 0 |
| 19 | -1.4504 | -2.5282E-04 | 2.3578E-06 | -8.6965E-08 | 1.633E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.33 | mm | 0.0133 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.26 | mm | 0.041 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 31.57 | mm | 0.126 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
- The stop is not in the table: the text puts it on the object side of the third lens group and
  prints no distance. The first surface of that group is used here.
