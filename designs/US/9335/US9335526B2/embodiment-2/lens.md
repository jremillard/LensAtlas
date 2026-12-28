# Zoom lens, 16 elements, 12.421 to 115.791 mm, f/4.15 to 5.8

- lens: US9335526B2/embodiment-2
- source: US9335526B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.421 to 115.791
- f_number: 4.15 to 5.8
- half_field_deg: 42.49 to 5.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 16 elements and 5 aspheric
surfaces. The focal length is 12.421 to 115.791 mm at f/4.15 to 5.8, with a half field of 42.49 to
5.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.421 | 4.15081 | 42.4899 | 0.7 | 30.3665 | 14.4786 | 1.6 | 5.7284 |
| 2 | 37.9234 | 5.00058 | 15.694 | 15.4112 | 15.6572 | 3.1429 | 4.0645 | 14.5977 |
| 3 | 115.7911 | 5.80043 | 5.2536 | 30.073 | 1 | 1.5024 | 5.5232 | 14.7749 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.5616 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 46.8269 | 6.9328 | 1.497 / 81.6 | element 2 |
| 3 | -199.9772 | 0.2 | air |  |
| 4 | 37.6963 | 3.6714 | 1.8042 / 46.5 | element 3 |
| 5 | 109.9273 | d5 | air |  |
| 6 | -283.4955 | 0.1 | 1.51358 / 51.6 | element 4, asphere |
| 7 | 513.4297 | 1 | 1.91082 / 35.2 | element 5 |
| 8 | 12.5736 | 7.0302 | air |  |
| 9 | -17.5899 | 0.6 | 1.883 / 40.8 | element 6 |
| 10 | -149.0194 | 0.2 | air |  |
| 11 | 105.1242 | 2.7542 | 1.95906 / 17.5 | element 7 |
| 12 | -35.9188 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 12.5045 | 4.0925 | 1.54814 / 45.8 | element 8 |
| 15 | -60.0677 | 0.2 | air |  |
| 16 | 17.4121 | 2.1017 | 1.58313 / 59.5 | element 9, asphere |
| 17 | -47.0642 | 0.55 | 1.91082 / 35.2 | element 10 |
| 18 | 13.5329 | 1.3 | air |  |
| 19 | 19.2283 | 4.9164 | 1.58913 / 61.3 | element 11, asphere |
| 20 | -10.7389 | 0.5 | 1.84666 / 23.8 | element 12 |
| 21 | -16.4545 | d21 | air |  |
| 22 | -119.2821 | 2.522 | 1.92286 / 20.9 | element 13 |
| 23 | -12.9329 | 0.8 | 1.88202 / 37.2 | element 14 |
| 24 | 12.0363 | d24 | air | asphere |
| 25 | 42.9231 | 7.4238 | 1.58913 / 61.3 | element 15, asphere |
| 26 | -14.2434 | 0.7 | 1.90366 / 31.3 | element 16 |
| 27 | -28.7456 | 18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.87195E-05 | -2.57784E-07 | 1.12371E-09 | -2.25069E-12 |
| 16 | 0 | -6.09744E-05 | -6.48449E-07 | -8.54942E-09 | 4.94395E-11 |
| 19 | 0 | -7.56525E-05 | 3.04293E-08 | 1.1271E-08 | -1.71193E-10 |
| 24 | 0 | -1.92125E-05 | -5.49351E-07 | 1.14022E-08 | -2.22955E-10 |
| 25 | 0 | 1.88062E-05 | 9.2772E-08 | -6.08728E-10 | 3.34374E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.421 | mm | 0.0497 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18 | mm | 0.072 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.4899 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 37.9234 | mm | 0.152 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18 | mm | 0.072 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.694 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 115.7911 | mm | 0.463 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18 | mm | 0.072 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.2536 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
