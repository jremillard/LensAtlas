# Zoom lens, 17 elements, 18.5 to 138 mm, f/3.43 to 5.89

- lens: US10670848B2/table-9
- source: US10670848B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 138
- f_number: 3.43 to 5.89
- half_field_deg: 38.99 to 5.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical device and
method for manufacturing variable power optical system". It has 17 elements and 3 aspheric surfaces.
The focal length is 18.5 to 138 mm at f/3.43 to 5.89, with a half field of 38.99 to 5.71 degrees.
The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d15 | d18 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.43 | 38.99 | 1.5 | 21.548 | 7.138 | 2.962 | 10.431 | 38.084237 |
| 2 | 69.9 | 5.19 | 11.12 | 28.127 | 6.77 | 3.763 | 6.338 | 5.722 | 73.943837 |
| 3 | 138 | 5.89 | 5.71 | 41.786 | 3 | 2 | 8.101 | 5 | 83.312501 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.3247 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 63.5937 | 8.546 | 1.59319 / 67.9 | element 2 |
| 3 | -343.9262 | 0.1 | air |  |
| 4 | 61.2261 | 5.226 | 1.816 / 46.62 | element 3 |
| 5 | 223.1789 | d5 | air |  |
| 6 | 222.2854 | 0.15 | 1.55389 / 38.23 | element 4, asphere |
| 7 | 153.3735 | 1.2 | 1.7725 / 49.61 | element 5 |
| 8 | 12.7983 | 5.804 | air |  |
| 9 | -34.0102 | 1 | 1.816 / 46.62 | element 6 |
| 10 | 60.7684 | 0.5 | air |  |
| 11 | 30.1743 | 5.169 | 1.84666 / 23.78 | element 7 |
| 12 | -28.1317 | 0.447 | air |  |
| 13 | -23.6928 | 1 | 1.883 / 40.76 | element 8 |
| 14 | -1288.8278 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 25.5131 | 5.026 | 1.52144 / 67 | element 9, asphere |
| 17 | -31.6553 | 1 | 1.85026 / 32.35 | element 10 |
| 18 | -55.3019 | d18 | air |  |
| 19 | 40.3899 | 1 | 2.00069 / 25.45 | element 11 |
| 20 | 25.8165 | 5.4 | 1.49782 / 82.51 | element 12 |
| 21 | -29.3499 | 2.5 | air |  |
| 22 | -73.6144 | 1.4 | 1.7725 / 49.61 | element 13, asphere |
| 23 | 19.1936 | 2.6 | 1.84666 / 23.78 | element 14 |
| 24 | 33.2373 | d24 | air |  |
| 25 | 178.7403 | 3.089 | 1.65311 / 47.08 | element 15 |
| 26 | -69.5056 | 0.1 | air |  |
| 27 | 48.3544 | 7.163 | 1.48749 / 70.4 | element 16 |
| 28 | -18.2461 | 1.3 | 1.90265 / 35.7 | element 17 |
| 29 | -44.2532 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 10.2598 | 1.2404E-05 | -3.23075E-08 | 7.25627E-11 | -1.73701E-13 |
| 16 | -1.2264 | -1.61628E-05 | -4.70348E-09 | -4.6453E-11 | 0 |
| 22 | -0.3275 | 5.63011E-06 | 2.27657E-08 | -2.38116E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.08 | mm | 0.152 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.99 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 69.9 | mm | 0.28 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73.94 | mm | 0.296 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.12 deg, position 2 | 14.25 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 138 | mm | 0.552 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 83.31 | mm | 0.333 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.71 deg, position 3 | 14.25 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
