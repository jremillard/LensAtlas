# Zoom lens, 18 elements, 16.49 to 77.79 mm, f/2.72 to 4.16

- lens: US10782512B2/example-1
- source: US10782512B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.49 to 77.79
- f_number: 2.72 to 4.16
- half_field_deg: 43.2 to 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 18 elements and 3 aspheric surfaces. The focal length
is 16.49 to 77.79 mm at f/2.72 to 4.16, with a half field of 43.2 to 10.4 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d27 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.49 | 2.72 | 43.2 | 2.1 | 18.846 | 1.434 | 9.397 | 37.993874 |
| 2 | 35 | 3.38 | 22 | 17.73 | 7.642 | 6.306 | 4.525 | 49.377794 |
| 3 | 77.79 | 4.16 | 10.4 | 35.502 | 1.11 | 9.411 | 1.42 | 63.528107 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.08408 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 61.989 | 6.8 | 1.59319 / 67.9 | element 2 |
| 3 | 2234.55748 | 0.1 | air |  |
| 4 | 54.61907 | 4.4 | 1.816 / 46.6 | element 3 |
| 5 | 160.87634 | d5 | air |  |
| 6 | 111.35036 | 0.2 | 1.56093 / 36.6 | element 4, asphere |
| 7 | 74.66256 | 1.2 | 1.816 / 46.6 | element 5 |
| 8 | 13.29818 | 6.45 | air |  |
| 9 | -26.94042 | 1 | 1.816 / 46.6 | element 6 |
| 10 | 41.14663 | 0.8 | air |  |
| 11 | 38.15106 | 4.5 | 1.84666 / 23.8 | element 7 |
| 12 | -28.49989 | 0.5 | air |  |
| 13 | -21.99346 | 1 | 1.883 / 40.7 | element 8 |
| 14 | -53.69291 | d14 | air |  |
| 15 | infinity | 1.6 | air | stop |
| 16 | 237.4024 | 3.5 | 1.54814 / 45.8 | element 9 |
| 17 | -29.52544 | 0.15 | air |  |
| 18 | 41.68613 | 4.2 | 1.51742 / 52.2 | element 10 |
| 19 | -26.949 | 1.1 | 1.902 / 25.3 | element 11 |
| 20 | -425.16586 | 0.1 | air |  |
| 21 | 37.61777 | 2.85 | 1.49782 / 82.6 | element 12 |
| 22 | -64.06628 | d22 | air |  |
| 23 | -69.82119 | 0.8 | 1.7905 / 45 | element 13, asphere |
| 24 | 24.8201 | 2 | 1.902 / 25.3 | element 14 |
| 25 | 100.53108 | 2.55 | air |  |
| 26 | -22.07831 | 1 | 1.816 / 46.6 | element 15 |
| 27 | -33.57787 | d27 | air |  |
| 28 | infinity | 4.6 | 1.49782 / 82.6 | element 16 |
| 29 | -20.9967 | 0.1 | air |  |
| 30 | 71.45078 | 6.1 | 1.49782 / 82.6 | element 17 |
| 31 | -20.0484 | 1.2 | 1.88202 / 37.2 | element 18 |
| 32 | -55.06437 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.91866E-05 | -3.07743E-08 | -1.44905E-10 | 1.15106E-12 | -1.9869E-15 |
| 23 | 0 | 3.75789E-06 | -1.80254E-08 | 0 | 0 | 0 |
| 32 | 0 | 7.4636E-06 | 8.05331E-09 | -4.65179E-11 | 2.16314E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.49 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.994 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.2 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.378 | mm | 0.198 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.0 deg, position 2 | 14.75 | mm | 0.295 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 77.79 | mm | 0.311 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.528 | mm | 0.254 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.4 deg, position 3 | 14.75 | mm | 0.295 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
