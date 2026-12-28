# Zoom lens, 18 elements, 17.92 to 83 mm, f/2.44 to 3.77

- lens: US10782512B2/example-2
- source: US10782512B2
- example: Example 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.92 to 83
- f_number: 2.44 to 3.77
- half_field_deg: 40 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 18 elements and 3 aspheric surfaces. The focal length
is 17.92 to 83 mm at f/2.44 to 3.77, with a half field of 40 to 9.5 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.92 | 2.44 | 40 | 2.65 | 18.429 | 1.4 | 9.476 | 41.536804 |
| 2 | 32 | 2.92 | 23.4 | 15.012 | 10.126 | 5.657 | 5.219 | 49.712218 |
| 3 | 83 | 3.77 | 9.5 | 36.908 | 2.4 | 9.876 | 1 | 65.540699 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.51126 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 65.36598 | 6.8 | 1.59319 / 67.9 | element 2 |
| 3 | -2500 | 0.1 | air |  |
| 4 | 53.28844 | 4.4 | 1.816 / 46.6 | element 3 |
| 5 | 148.73119 | d5 | air |  |
| 6 | 98.04448 | 0.2 | 1.56093 / 36.6 | element 4, asphere |
| 7 | 60 | 1.2 | 1.804 / 46.6 | element 5 |
| 8 | 14.40723 | 6.471 | air |  |
| 9 | -27 | 1 | 1.816 / 46.6 | element 6 |
| 10 | 49.41381 | 0.749 | air |  |
| 11 | 42.7651 | 4.5 | 1.84666 / 23.8 | element 7 |
| 12 | -29.37797 | 1 | air |  |
| 13 | -19.04811 | 1 | 1.883 / 40.7 | element 8 |
| 14 | -46.90749 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 436.00582 | 2.927 | 1.54814 / 45.8 | element 9 |
| 17 | -30.11148 | 0.15 | air |  |
| 18 | 59.43487 | 4 | 1.48749 / 70.3 | element 10 |
| 19 | -28.97361 | 1.1 | 1.902 / 25.3 | element 11 |
| 20 | -62.61619 | 0.1 | air |  |
| 21 | 56.98362 | 2.75 | 1.49782 / 82.6 | element 12 |
| 22 | -76.57983 | d22 | air |  |
| 23 | -41.28693 | 0.8 | 1.7905 / 45 | element 13, asphere |
| 24 | 37.52861 | 2 | 1.902 / 25.3 | element 14 |
| 25 | -3339.5198 | 3 | air |  |
| 26 | -26.16246 | 1 | 1.72916 / 54.6 | element 15 |
| 27 | -49.02058 | d27 | air |  |
| 28 | 36.11715 | 4.6 | 1.49782 / 82.6 | element 16 |
| 29 | -43.89441 | 0.1 | air |  |
| 30 | 67.43312 | 1.2 | 1.91748 / 28.6 | element 17 |
| 31 | 25.37662 | 1.31 | air |  |
| 32 | 37.12949 | 4.271 | 1.49786 / 82.5 | element 18 |
| 33 | -39.019 | d33 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.8547E-05 | -4.02525E-08 | 2.54277E-10 | -1.05685E-12 | 3.8062E-15 |
| 23 | 0 | 3.8587E-06 | 6.25371E-10 | 0 | 0 | 0 |
| 33 | -4.9324 | 2.65953E-06 | 1.69344E-08 | -8.71281E-13 | 1.49597E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.92 | mm | 0.0717 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.537 | mm | 0.166 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.0 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 32 | mm | 0.128 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.713 | mm | 0.199 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.4 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 83 | mm | 0.332 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.542 | mm | 0.262 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.5 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
