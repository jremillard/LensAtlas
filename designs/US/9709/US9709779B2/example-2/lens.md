# Zoom lens, 20 elements, 10.303 to 96.993 mm, f/4.12 to 5.81

- lens: US9709779B2/example-2
- source: US9709779B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.303 to 96.993
- f_number: 4.12 to 5.81
- half_field_deg: 40.44 to 4.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and method for producing variable magnification". It has 20 elements and 3 aspheric
surfaces. The focal length is 10.303 to 96.993 mm at f/4.12 to 5.81, with a half field of 40.44 to
4.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d17 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3026 | 4.12 | 40.44283 | 2.10606 | 19.66416 | 4.27874 | 3.43763 | 14.056796 |
| 2 | 30 | 5.48 | 14.85841 | 20.13084 | 6.24359 | 4.97381 | 2.74256 | 27.805321 |
| 3 | 96.99284 | 5.81 | 4.72723 | 40.20889 | 1.8 | 1.8 | 5.91637 | 34.115549 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.1831 | 1.7 | 2.001 / 29.14 | element 1 |
| 2 | 36.639 | 8.1 | 1.49782 / 82.57 | element 2 |
| 3 | -399.3519 | 0.1 | air |  |
| 4 | 43.2076 | 6 | 1.883 / 40.66 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | 436.5967 | 0.1 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 87.0031 | 1.1 | 1.83481 / 42.73 | element 5 |
| 8 | 8.3001 | 5.35 | air |  |
| 9 | -12.6073 | 1 | 1.755 / 52.34 | element 6 |
| 10 | -32.7993 | 0.8 | air |  |
| 11 | 41.1197 | 2.95 | 1.80809 / 22.74 | element 7 |
| 12 | -19.6043 | 0.9 | 1.883 / 40.66 | element 8 |
| 13 | -73.1316 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 22.3725 | 0.9 | 1.90265 / 35.73 | element 9 |
| 16 | 12.2299 | 3.45 | 1.67003 / 47.14 | element 10 |
| 17 | -59.6992 | d17 | air |  |
| 18 | 13.739 | 3.6 | 1.49782 / 82.57 | element 11 |
| 19 | -24.8201 | 0.9 | 2.00069 / 25.46 | element 12 |
| 20 | -270.0138 | 2.2 | air |  |
| 21 | -117.0547 | 2.05 | 1.84666 / 23.8 | element 13 |
| 22 | -15.985 | 1 | 1.77377 / 47.25 | element 14 |
| 23 | 24.175 | 2.0836 | air | asphere |
| 24 | 66.3654 | 2.8 | 1.56883 / 56 | element 15 |
| 25 | -15.4473 | 0.1 | air |  |
| 26 | 44.9939 | 2.75 | 1.51742 / 52.2 | element 16 |
| 27 | -15.2012 | 0.9 | 1.90366 / 31.27 | element 17 |
| 28 | 29.9926 | 0.3 | air |  |
| 29 | 14.6093 | 5.05 | 1.6727 / 32.19 | element 18 |
| 30 | -9.1997 | 0.9 | 2.00069 / 25.46 | element 19 |
| 31 | -24.3892 | 1.4 | air |  |
| 32 | -12.8617 | 1 | 1.85135 / 40.1 | element 20 |
| 33 | -27.4946 | d33 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 19 | 9.17458E-05 | -6.51986E-07 | 2.6989E-09 | -1.23751E-11 |
| 23 | -0.5177 | -7.24815E-06 | -3.60139E-07 | 4.0563E-09 | 0 |
| 33 | -21 | -1.2278E-04 | 8.2836E-07 | -6.05245E-09 | -9.88805E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3026 | mm | 0.0412 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.05688 | mm | 0.0562 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.44283 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.80535 | mm | 0.111 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 96.99284 | mm | 0.388 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.11509 | mm | 0.136 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
