# Zoom lens, 20 elements, 24.7 to 82.45 mm, f/2.88 to 4.12

- lens: US10018814B2/example-1
- source: US10018814B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 82.45
- f_number: 2.88 to 4.12
- half_field_deg: 41.2 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 20 elements and 4 aspheric surfaces. The focal length
is 24.7 to 82.45 mm at f/2.88 to 4.12, with a half field of 41.2 to 14.4 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d28 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 2.88 | 41.2 | 1.5 | 23.482 | 9.245 | 2 | 25.126 |
| 2 | 49.5 | 3.61 | 23.5 | 14.321 | 6.878 | 7.876 | 8.505 | 34.23 |
| 3 | 82.45 | 4.12 | 14.4 | 30.131 | 1.5 | 9.245 | 8.562 | 43.854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 381.35819 | 2 | 1.92286 / 20.9 | element 1 |
| 2 | 118.42462 | 5.839 | 1.59319 / 67.9 | element 2 |
| 3 | -500 | 0.1 | air |  |
| 4 | 51.34579 | 5.946 | 1.755 / 52.3 | element 3 |
| 5 | 140.29515 | d5 | air |  |
| 6 | 153.53752 | 0.1 | 1.56093 / 36.6 | element 4, asphere |
| 7 | 100.88513 | 1.25 | 1.83481 / 42.7 | element 5 |
| 8 | 15.12764 | 9.324 | air |  |
| 9 | -29.69865 | 1 | 1.804 / 46.6 | element 6 |
| 10 | -197.12774 | 0.1 | air |  |
| 11 | 127.34178 | 5.891 | 1.80809 / 22.7 | element 7 |
| 12 | -24.40815 | 0.725 | air |  |
| 13 | -21.03104 | 1.2 | 1.88202 / 37.2 | element 8 |
| 14 | -47.84526 | d14 | air | asphere |
| 15 | 104.68107 | 2.068 | 1.72903 / 54 | element 9, asphere |
| 16 | -238.15028 | 1 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 33.71098 | 1 | 1.71999 / 50.3 | element 10 |
| 19 | 21.08311 | 5.564 | 1.49782 / 82.6 | element 11 |
| 20 | -287.3208 | 0.1 | air |  |
| 21 | 44.42896 | 4.104 | 1.48749 / 70.3 | element 12 |
| 22 | -74.98744 | 0.1 | air |  |
| 23 | 93.37205 | 4.53 | 1.95 / 29.4 | element 13 |
| 24 | -30.50479 | 1 | 1.79504 / 28.7 | element 14 |
| 25 | 21.31099 | d25 | air |  |
| 26 | 42.79038 | 5.914 | 1.58313 / 59.4 | element 15 |
| 27 | -19.56656 | 1 | 1.79504 / 28.7 | element 16 |
| 28 | -36.93977 | d28 | air |  |
| 29 | -157.49872 | 3.569 | 1.84666 / 23.8 | element 17 |
| 30 | -23.26034 | 1 | 1.76802 / 49.2 | element 18 |
| 31 | 33.47331 | 3.639 | air | asphere |
| 32 | 32.59617 | 9.754 | 1.49782 / 82.6 | element 19 |
| 33 | -21.57307 | 1.578 | air |  |
| 34 | -20.70024 | 1.35 | 1.90366 / 31.3 | element 20 |
| 35 | -59.06966 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.00626E-05 | -2.34691E-08 | 4.64513E-11 | -8.81427E-14 | 1.221E-16 |
| 14 | 0 | -5.05678E-06 | -8.17158E-09 | -3.38974E-11 | 0 | 0 |
| 15 | 0 | -8.97022E-06 | -1.67376E-09 | -7.29023E-12 | 0 | 0 |
| 31 | 0 | 1.1215E-06 | -1.21533E-08 | 6.82916E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25.126 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.2 deg, position 1 | 19.55 | mm | 0.391 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.23 | mm | 0.137 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 82.45 | mm | 0.33 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.854 | mm | 0.175 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
