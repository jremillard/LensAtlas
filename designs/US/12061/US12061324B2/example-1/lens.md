# Zoom lens, 17 elements, 24.75 to 67.88 mm, f/2.92

- lens: US12061324B2/example-1
- source: US12061324B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.75 to 67.88
- f_number: 2.92
- half_field_deg: 42.68 to 16.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 17 elements and 4 aspheric surfaces. The focal length is
24.75 to 67.88 mm at f/2.92, with a half field of 42.68 to 16.99 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d25 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.75 | 2.918 | 42.6815 | 1.78 | 19.285 | 9.167 | 5.179 | 2.679 | 6.344 | 11.699613 |
| 2 | 35 | 2.919 | 31.4335 | 11.383 | 9.934 | 6.537 | 7.338 | 3.818 | 6.725 | 15.446198 |
| 3 | 67.88 | 2.919 | 16.993 | 30.246 | 2.013 | 1.493 | 19.018 | 2.616 | 2.168 | 28.383611 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 234.3873 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 109.518 | 5.2 | 1.755 / 52.34 | element 2 |
| 3 | 389.6852 | 0.2 | air |  |
| 4 | 59.0627 | 5.7 | 1.7725 / 49.62 | element 3 |
| 5 | 135.3649 | d5 | air |  |
| 6 | 218.442 | 2 | 1.74389 / 49.53 | element 4, asphere |
| 7 | 18.6957 | 9.658 | air |  |
| 8 | -59.6856 | 1.3 | 1.7725 / 49.62 | element 5 |
| 9 | 59.6856 | 0.442 | air |  |
| 10 | 39.2099 | 6.4 | 1.72825 / 28.38 | element 6 |
| 11 | -48.6731 | 1.933 | air |  |
| 12 | -26.4065 | 1.3 | 1.618 / 63.34 | element 7 |
| 13 | -71.7612 | d13 | air |  |
| 14 | infinity | 1.712 | air | stop |
| 15 | 71.8876 | 2.5 | 1.6937 / 53.32 | element 8, asphere |
| 16 | 127.6411 | 0.716 | air |  |
| 17 | 38.7492 | 5.9 | 1.59319 / 67.9 | element 9 |
| 18 | -105.4274 | d18 | air |  |
| 19 | 67.0276 | 1.3 | 1.738 / 32.33 | element 10 |
| 20 | 19.5126 | 9.7 | 1.49782 / 82.57 | element 11 |
| 21 | -50.5609 | d21 | air |  |
| 22 | -23.9237 | 1.2 | 1.72047 / 34.71 | element 12 |
| 23 | -56.2081 | 0.2 | air |  |
| 24 | 103.1749 | 5.9 | 1.59349 / 67 | element 13 |
| 25 | -33.0197 | d25 | air |  |
| 26 | -70.6288 | 3.5 | 1.79189 / 45.04 | element 14 |
| 27 | -38.2153 | d27 | air | asphere |
| 28 | -44.7794 | 3 | 1.94595 / 17.98 | element 15 |
| 29 | -32.3665 | 0.2 | air |  |
| 30 | -90.7689 | 1.5 | 1.85207 / 40.15 | element 16, asphere |
| 31 | 89.9174 | 7.847 | air |  |
| 32 | -24.2067 | 1.4 | 1.6524 / 55.27 | element 17 |
| 33 | -38.8348 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 5.28E-06 | -5.42E-09 | 1.33E-11 | -2.05E-14 | 2.05E-17 |
| 15 | 0 | -4.56E-06 | -1.4E-10 | -8.81E-13 | -8.43E-15 | 0 |
| 27 | 0 | 1.1E-05 | -2.36E-08 | 1.43E-10 | -5.03E-13 | 7.52E-16 |
| 30 | 0 | -2.11E-06 | -2.12E-08 | 3.23E-11 | -8.72E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.75 | mm | 0.099 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.701 | mm | 0.0468 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.6815 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.449 | mm | 0.0618 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.88 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.388 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
