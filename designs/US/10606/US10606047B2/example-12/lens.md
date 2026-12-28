# Zoom lens, 18 elements, 16.4 to 34 mm, f/2.9 to 2.92

- lens: US10606047B2/example-12
- source: US10606047B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.9 to 2.92
- half_field_deg: 53.9 to 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 18 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.9 to 2.92, with a half field of
53.9 to 30.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d23 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.9 | 53.9 | 25.6 | 3 | 12 | 28.551 |
| 2 | 23.5 | 2.9 | 40.9 | 11.376 | 8.539 | 6.266 | 37.243 |
| 3 | 34 | 2.92 | 30.4 | 2 | 11.662 | 1.2 | 52.408 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.0242 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 16.7164 | 13.599 | air | asphere |
| 3 | -200 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 73.09691 | 3.347 | air |  |
| 5 | -108.14702 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 51.28745 | 1.2 | air |  |
| 7 | 49.11741 | 5.183 | 1.7552 / 27.6 | element 4 |
| 8 | -189.76183 | d8 | air |  |
| 9 | 56.47818 | 3.732 | 1.64769 / 33.7 | element 5 |
| 10 | -178.32704 | 0.1 | air |  |
| 11 | 49.11563 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 21.22809 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 54.71456 | 5.921 | air |  |
| 14 | 36.94523 | 6.983 | 1.497 / 81.7 | element 8 |
| 15 | -38.41319 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -64.26981 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -68.05346 | 3.817 | 1.84666 / 23.8 | element 10 |
| 19 | -23.99004 | 1.3 | 1.90366 / 31.3 | element 11 |
| 20 | -88.38043 | 1.5 | air |  |
| 21 | -87.17709 | 1.3 | 1.804 / 46.6 | element 12 |
| 22 | 29.35808 | 3.856 | 1.80518 / 25.4 | element 13 |
| 23 | 129.21902 | d23 | air | asphere |
| 24 | 32.43952 | 7.387 | 1.497 / 81.7 | element 14 |
| 25 | -47.46555 | 0.1 | air |  |
| 26 | 46.53091 | 8.006 | 1.497 / 81.7 | element 15 |
| 27 | -28 | 1.5 | 1.7495 / 35.2 | element 16 |
| 28 | 220.75671 | 0.5 | air |  |
| 29 | 83.84132 | 5.139 | 1.497 / 81.7 | element 17 |
| 30 | -60 | 2 | 1.8061 / 41 | element 18 |
| 31 | 717.42318 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.32066E-06 | -2.90839E-09 | -6.61517E-12 | 8.98619E-15 |
| 2 | -1 | 1.50281E-05 | -5.84806E-09 | 1.11035E-10 | -4.24353E-13 |
| 3 | 0 | -1.65518E-06 | 3.70661E-09 | 1.62176E-11 | -1.68192E-13 |
| 23 | 0 | -1.77911E-06 | 2.96559E-09 | -9.96675E-12 | 3.84312E-14 |
| 31 | 0 | 1.45699E-05 | 4.8854E-09 | 2.17942E-11 | -6.47982E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 28.551 | mm | 0.114 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.9 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 23.5 | mm | 0.094 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.243 | mm | 0.149 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.408 | mm | 0.21 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
