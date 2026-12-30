# Camera lens, 14 elements, 58.199 mm, f/2.88

- lens: US12663611B2/example-1
- source: US12663611B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58.199
- f_number: 2.88
- half_field_deg: 20.58
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 14 elements and one aspheric surface. The focal length is
58.199 mm at f/2.88, with a half field of 20.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.58 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.9676 | 1 | 1.816 / 46.59 | element 1 |
| 2 | 24.5834 | 8.377 | air |  |
| 3 | 39.1849 | 3.877 | 1.90366 / 31.27 | element 2 |
| 4 | 359.9017 | 12.338 | air |  |
| 5 | 80.4619 | 1 | 1.85026 / 32.35 | element 3 |
| 6 | 27.7147 | 2.519 | air |  |
| 7 | 270.1842 | 2.882 | 1.804 / 46.6 | element 4 |
| 8 | -69.3419 | 0.2 | air |  |
| 9 | 30.8966 | 6.189 | 1.59319 / 67.9 | element 5 |
| 10 | -36.3993 | 0.2 | air |  |
| 11 | -50.2592 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 77.1654 | 3.308 | 1.816 / 46.59 | element 7 |
| 13 | -73.3678 | 1.136 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | 3039.8536 | 1 | 1.90366 / 31.27 | element 8 |
| 16 | 26.6247 | 3.179 | air |  |
| 17 | -37.1406 | 1 | 1.72047 / 34.71 | element 9 |
| 18 | 105.9932 | 0.237 | air |  |
| 19 | 69.8034 | 3.653 | 1.94595 / 17.98 | element 10 |
| 20 | -54.1523 | 24.22 | air |  |
| 21 | 285.7257 | 6.48 | 1.59319 / 67.9 | element 11 |
| 22 | -41.9044 | 0.362 | air |  |
| 23 | 127.284 | 4.094 | 1.59349 / 67 | element 12, asphere |
| 24 | -137.618 | 15.048 | air |  |
| 25 | -42.9609 | 1 | 1.80518 / 25.45 | element 13 |
| 26 | 61.3138 | 0.2 | air |  |
| 27 | 36.3529 | 4.66 | 1.48749 / 70.31 | element 14 |
| 28 | 95.2752 | 18.238472 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | -1.09713E-06 | 2.87783E-09 | -1.07908E-11 | 1.5591E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.199 | mm | 0.233 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.233 | mm | 0.0729 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.58 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 23, A4. The table gives 1.09713E-06, and this file uses -1.09713E-06
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 44 times smaller, and over the field about 12 times.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 20.972): the printed height is that without distortion.
