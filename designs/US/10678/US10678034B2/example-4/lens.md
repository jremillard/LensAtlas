# Zoom lens, 18 elements, 16.4 to 34 mm, f/2.85 to 2.87

- lens: US10678034B2/example-4
- source: US10678034B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 34
- f_number: 2.85 to 2.87
- half_field_deg: 53.9 to 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for manufacturing variable magnification optical system". It has 18 elements
and 5 aspheric surfaces. The focal length is 16.4 to 34 mm at f/2.85 to 2.87, with a half field of
53.9 to 29.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d21 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.85 | 53.9 | 24.176 | 3 | 2.035 | 16 | 26.615 |
| 2 | 24.5 | 2.88 | 38.5 | 10.171 | 14.001 | 4.457 | 8.528 | 31.66 |
| 3 | 34 | 2.87 | 29.6 | 2.298 | 23.546 | 2 | 1.2 | 41.455 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.25434 | 3 | 1.7669 / 46.9 | element 1, asphere |
| 2 | 17.13465 | 12.086 | air | asphere |
| 3 | -200 | 1.7 | 1.7669 / 46.9 | element 2, asphere |
| 4 | 99.36571 | 1.934 | air |  |
| 5 | -702.67887 | 1.7 | 1.497 / 81.7 | element 3 |
| 6 | 45.42128 | 1.2 | air |  |
| 7 | 45.47188 | 6.037 | 1.7552 / 27.6 | element 4 |
| 8 | -335.54839 | d8 | air |  |
| 9 | 52.73871 | 6.048 | 1.64769 / 33.7 | element 5 |
| 10 | -167.28882 | 0.1 | air |  |
| 11 | 55.01437 | 1 | 1.84666 / 23.8 | element 6 |
| 12 | 20.79608 | 4.835 | 1.60342 / 38 | element 7 |
| 13 | 68.48478 | 5.77 | air |  |
| 14 | 48.68485 | 6.332 | 1.497 / 81.7 | element 8 |
| 15 | -36.34788 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -49.89711 | d16 | air |  |
| 17 | infinity | 3.263 | air | stop |
| 18 | -37.12733 | 1.3 | 1.90366 / 31.3 | element 10 |
| 19 | -213.84119 | 0.1 | air |  |
| 20 | -3697.4139 | 2.901 | 1.84666 / 23.8 | element 11 |
| 21 | -52.57832 | d21 | air |  |
| 22 | -113.43754 | 1.3 | 1.804 / 46.6 | element 12 |
| 23 | 27.30005 | 3.766 | 1.80518 / 25.4 | element 13 |
| 24 | 90.97626 | d24 | air | asphere |
| 25 | 32.8237 | 7.685 | 1.497 / 81.7 | element 14 |
| 26 | -46.49495 | 0.1 | air |  |
| 27 | 47.76928 | 8.611 | 1.497 / 81.7 | element 15 |
| 28 | -28 | 1.5 | 1.7495 / 35.2 | element 16 |
| 29 | 179.04198 | 0.5 | air |  |
| 30 | 80.91519 | 5.824 | 1.497 / 81.7 | element 17 |
| 31 | -60 | 2 | 1.8061 / 41 | element 18 |
| 32 | 728.12773 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.55253E-06 | -2.06216E-09 | -3.73822E-12 | 6.17187E-15 |
| 2 | -1 | 8.20822E-06 | -1.9455E-09 | 8.73648E-11 | -2.71723E-13 |
| 3 | 0 | -2.79582E-06 | -3.37193E-09 | 4.749E-11 | -1.88234E-13 |
| 24 | 0 | -1.52089E-06 | 2.03534E-09 | 7.28188E-12 | -3.57628E-14 |
| 32 | 0 | 1.34254E-05 | 8.78505E-09 | -2.82571E-12 | 6.66429E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 26.615 | mm | 0.106 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.9 deg, position 1 | 20 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.5 | mm | 0.098 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.66 | mm | 0.127 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 38.5 deg, position 2 | 20 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.455 | mm | 0.166 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 29.6 deg, position 3 | 20 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
