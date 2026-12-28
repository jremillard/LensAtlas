# Zoom lens, 17 elements, 16.4 to 34 mm, f/2.83 to 2.9

- lens: US10606047B2/example-6
- source: US10606047B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.83 to 2.9
- half_field_deg: 53.7 to 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 17 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.83 to 2.9, with a half field of
53.7 to 30.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d23 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.83 | 53.7 | 25.331 | 3 | 11.785 | 26.814 |
| 2 | 23.5 | 2.84 | 40.5 | 11.804 | 11.367 | 6.392 | 33.896 |
| 3 | 34 | 2.9 | 30.2 | 2 | 14.56 | 1.2 | 48.769 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.45565 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.7164 | 13.249 | air | asphere |
| 3 | -200 | 1.8 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 140.79042 | 2.774 | air |  |
| 5 | -91.00641 | 1.7 | 1.49782 / 82.6 | element 3 |
| 6 | 130.91139 | 1.2 | air |  |
| 7 | 57.71328 | 4.309 | 1.7552 / 27.6 | element 4 |
| 8 | -391.1842 | d8 | air |  |
| 9 | 57.45469 | 3.759 | 1.57957 / 53.7 | element 5 |
| 10 | -136.0462 | 0.1 | air |  |
| 11 | 63.50444 | 1.4 | 1.84666 / 23.8 | element 6 |
| 12 | 22.40727 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 125.90248 | 5.722 | air |  |
| 14 | 62.3021 | 4.178 | 1.49782 / 82.6 | element 8 |
| 15 | -89.5904 | d15 | air |  |
| 16 | infinity | 3.263 | air | stop |
| 17 | -44.41333 | 1 | 1.804 / 46.6 | element 9 |
| 18 | 364.43292 | 0.1 | air |  |
| 19 | 88.64581 | 3.07 | 1.84666 / 23.8 | element 10 |
| 20 | -128.41166 | 2 | air |  |
| 21 | -105.41745 | 1 | 1.804 / 46.6 | element 11 |
| 22 | 31.4715 | 3.668 | 1.80518 / 25.4 | element 12 |
| 23 | 117.62838 | d23 | air | asphere |
| 24 | 32.8051 | 9.246 | 1.49782 / 82.6 | element 13 |
| 25 | -24.51709 | 1.5 | 1.8044 / 39.6 | element 14 |
| 26 | -41.14254 | 0.1 | air |  |
| 27 | 29.14204 | 1.5 | 1.801 / 34.9 | element 15 |
| 28 | 16.11298 | 14.456 | 1.49782 / 82.6 | element 16 |
| 29 | -33.6199 | 1.759 | air |  |
| 30 | -29.20249 | 2 | 1.80604 / 40.7 | element 17 |
| 31 | -200 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.98258E-07 | 1.75025E-09 | -7.04385E-12 | 6.72581E-15 |
| 2 | -1 | 6.66652E-06 | 7.09047E-10 | 7.3349E-11 | -2.47224E-13 |
| 3 | 0 | -4.11933E-06 | -1.72136E-09 | 1.46976E-11 | -1.21272E-13 |
| 23 | 0 | -1.67444E-06 | -3.26939E-09 | 3.01005E-11 | -7.44169E-14 |
| 31 | 0 | 9.56902E-06 | -6.32519E-09 | 1.023E-11 | -1.47998E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 26.814 | mm | 0.107 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.7 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.896 | mm | 0.136 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.769 | mm | 0.195 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
