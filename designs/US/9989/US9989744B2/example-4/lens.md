# Zoom lens, 19 elements, 10.3 to 97 mm, f/4.09 to 5.81

- lens: US9989744B2/example-4
- source: US9989744B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 97
- f_number: 4.09 to 5.81
- half_field_deg: 40.21 to 4.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and method for producing variable magnification optical system". It has 19 elements and 3
aspheric surfaces. The focal length is 10.3 to 97 mm at f/4.09 to 5.81, with a half field of 40.21
to 4.76 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d17 | d23 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.09 | 40.21337 | 2.1 | 17.38897 | 4.87082 | 2.59389 | 5.29632 | 13.94946 |
| 2 | 50.00013 | 5.78 | 9.15519 | 28.5 | 3.31447 | 3.98262 | 3.48209 | 3.42829 | 33.44353 |
| 3 | 97.00039 | 5.81 | 4.75685 | 39.66696 | 2 | 1.6 | 5.86471 | 3.3 | 33.067976 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.5118 | 1.6 | 2.0033 / 28.27 | element 1 |
| 2 | 39.3751 | 7.4 | 1.49782 / 82.57 | element 2 |
| 3 | -463.5701 | 0.1 | air |  |
| 4 | 40.3116 | 5.4 | 1.83481 / 42.73 | element 3 |
| 5 | 241.9089 | d5 | air |  |
| 6 | 79.9711 | 1 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 8.1252 | 4.85 | air |  |
| 8 | -14.2116 | 1 | 1.883 / 40.66 | element 5 |
| 9 | 124.9279 | 0.1 | air |  |
| 10 | 30.8124 | 3.35 | 1.80809 / 22.74 | element 6 |
| 11 | -15.1873 | 0.3 | air |  |
| 12 | -13.2222 | 1 | 1.883 / 40.66 | element 7 |
| 13 | -23.0302 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 26.1923 | 1 | 1.954 / 33.46 | element 8 |
| 16 | 12.2483 | 2.85 | 1.71999 / 50.27 | element 9 |
| 17 | -43.5073 | d17 | air |  |
| 18 | 14.5527 | 2.85 | 1.49782 / 82.57 | element 10 |
| 19 | -40.3302 | 1 | 1.95 / 29.37 | element 11 |
| 20 | 173.4596 | 2.15 | air |  |
| 21 | -105.0156 | 1 | 1.8061 / 40.71 | element 12, asphere |
| 22 | 10.9037 | 2.2 | 1.80809 / 22.74 | element 13 |
| 23 | 28.6084 | d23 | air |  |
| 24 | 30.6882 | 2.85 | 1.57957 / 53.74 | element 14 |
| 25 | -18.3905 | 0.1 | air |  |
| 26 | 18.8919 | 3.6 | 1.51823 / 58.82 | element 15 |
| 27 | -13.1344 | 1 | 2.00069 / 25.46 | element 16 |
| 28 | -2198.5412 | 0.75 | air |  |
| 29 | 412.2295 | 1 | 1.954 / 33.46 | element 17 |
| 30 | 12.8823 | 3.5 | 1.7552 / 27.57 | element 18 |
| 31 | -23.7185 | 1.15 | air |  |
| 32 | -16.1296 | 1 | 1.8061 / 40.71 | element 19 |
| 33 | -97.3104 | d33 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -9.7294 | 4.64796E-05 | -4.09659E-07 | 2.44519E-09 | -9.90503E-12 |
| 21 | -2.576 | 1.7259E-05 | 9.45415E-08 | -1.00397E-09 | 0 |
| 33 | -20.8082 | -1.67719E-05 | -2.11776E-07 | -4.15932E-10 | -1.15008E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.94944 | mm | 0.0558 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.21337 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 50.00013 | mm | 0.2 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.44346 | mm | 0.134 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 97.00039 | mm | 0.388 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.068 | mm | 0.132 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
