# Zoom lens, 15 elements, 9.17 to 86.4 mm, f/2.9 to 5.7

- lens: US7199940B2/table-1
- source: US7199940B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 9.17 to 86.4
- f_number: 2.9 to 5.7
- half_field_deg: 33.3 to 3.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 15 elements and one
aspheric surface. The focal length is 9.17 to 86.4 mm at f/2.9 to 5.7, with a half field of 33.3 to
3.7 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d24 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.17 | 2.9 | 33.3 | 3.8 | 28.0445 | 6.2596 | 5.9789 | 3.201 | 1.02803 |
| 2 | 14 | 3.2 | 22.05 | 10.5769 | 21.0041 | 4.4013 | 10.0029 | 3.1976 | 1.02601 |
| 3 | 40 | 4.1 | 8 | 26.0958 | 8.6209 | 2.2032 | 16.8265 | 6.4023 | 1.00203 |
| 4 | 86.4 | 5.7 | 3.7 | 31.7742 | 2.1979 | 1.6021 | 32.7317 | 4.6811 | 0.951953 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.9674 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 57.77 | 6.9 | 1.64 / 60.09 | element 2 |
| 3 | -449.0606 | 0.1 | air |  |
| 4 | 37.6081 | 5.5 | 1.49782 / 82.52 | element 3 |
| 5 | 146.3156 | d5 | air |  |
| 6 | -383.8145 | 1.2 | 1.834 / 37.17 | element 4 |
| 7 | 11.0333 | 4.95 | air |  |
| 8 | -27.739 | 0.9 | 1.816 / 46.63 | element 5 |
| 9 | 59.3532 | 0.3 | air |  |
| 10 | 25.1431 | 3.75 | 1.84666 / 23.78 | element 6 |
| 11 | -25.127 | 0.9 | 1.713 / 53.85 | element 7 |
| 12 | 133.1648 | d12 | air |  |
| 13 | 50.4203 | 1.6 | 1.62004 / 36.26 | element 8 |
| 14 | 19.0995 | 3 | 1.49782 / 82.52 | element 9 |
| 15 | -34.0289 | 0.8 | air |  |
| 16 | infinity | 1.8 | air | stop |
| 17 | 13.009 | 3.6 | 1.65844 / 50.88 | element 10 |
| 18 | -16.3853 | 2 | 1.79952 / 42.24 | element 11 |
| 19 | 18.9993 | d19 | air |  |
| 20 | 21.2799 | 3.1 | 1.76802 / 49.23 | element 12, asphere |
| 21 | -24.3268 | 0.1 | air |  |
| 22 | 31.6627 | 3.9 | 1.48749 / 70.24 | element 13 |
| 23 | -16.2608 | 0.9 | 1.834 / 37.17 | element 14 |
| 24 | 13.1942 | d24 | air |  |
| 25 | 17.1071 | 2.9 | 1.48749 / 70.24 | element 15 |
| 26 | 104.4871 | d26 | air |  |
| 27 | infinity | 1.72 | 1.54437 / 70.51 |  |
| 28 | infinity | 1.441 | air |  |
| 29 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | -6.1304E-05 | -1.4325E-07 | 1.9049E-09 | -3.149E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.17 | mm | 0.0367 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 40 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 86.4 | mm | 0.346 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
