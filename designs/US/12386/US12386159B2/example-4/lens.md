# Zoom lens, 16 elements, 10.31023 to 19.4 mm, f/4.6301 to 5.83553

- lens: US12386159B2/example-4
- source: US12386159B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.31023 to 19.4
- f_number: 4.6301 to 5.83553
- half_field_deg: 28.19877 to 18.68029
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 16 elements and 3 aspheric surfaces. The focal
length is 10.31023 to 19.4 mm at f/4.6301 to 5.83553, with a half field of 28.2 to 18.68 degrees.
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
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 | d19 | d21 | d23 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.31023 | 4.6301 | 28.19877 | 26.1646 | 1.80195 | 1.45964 | 0.6974 | 5.72006 | 36.69978 | 0.103288 |
| 2 | 15.00257 | 5.23998 | 22.43772 | 9.84165 | 1.80195 | 2.6478 | 0.6974 | 4.5319 | 44.28838 | 0.106983 |
| 3 | 19.4 | 5.83553 | 18.68029 | 1.87301 | 1.80195 | 3.18161 | 0.6974 | 3.99809 | 52.07794 | 0.111578 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.1955 | 2.4 | 1.7725 / 49.62 | element 1 |
| 2 | 18.1031 | 0.2 | 1.56093 / 36.64 | element 2 |
| 3 | 12.8098 | 13.5 | air | asphere |
| 4 | 38.7281 | 0.2 | 1.55389 / 38.09 | element 3, asphere |
| 5 | 33.8 | 1.5 | 1.8061 / 40.97 | element 4 |
| 6 | 15.4815 | 6.41 | air |  |
| 7 | -213.939 | 1.3 | 1.6968 / 49.61 | element 5 |
| 8 | 48.4224 | 0.1 | air |  |
| 9 | 25.7571 | 4.15 | 1.71736 / 29.57 | element 6 |
| 10 | -228.544 | d10 | air |  |
| 11 | 25.4457 | 2.55 | 1.72825 / 28.38 | element 7 |
| 12 | -15.8585 | 0.8 | 1.91082 / 35.25 | element 8 |
| 13 | 28.6288 | 1.92 | air |  |
| 14 | -195.244 | 1.58 | 1.5168 / 63.88 | element 9 |
| 15 | -24.949 | 1.45 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 21.5531 | 3.28 | 1.53172 / 48.78 | element 10 |
| 18 | -15.0486 | 0.9 | 1.91082 / 35.25 | element 11 |
| 19 | -23.5039 | d19 | air |  |
| 20 | -112.948 | 0.8 | 1.91082 / 35.25 | element 12 |
| 21 | 28.2311 | d21 | air |  |
| 22 | 18.6211 | 1.83 | 1.5168 / 63.88 | element 13 |
| 23 | 77.6694 | d23 | air |  |
| 24 | -59.8503 | 1.36 | 1.5311 / 55.91 | element 14 |
| 25 | -34.4312 | 0.6 | air | asphere |
| 26 | -136.828 | 0.8 | 1.91082 / 35.25 | element 15 |
| 27 | 21.0189 | 5.6 | 1.48749 / 70.31 | element 16 |
| 28 | -15.2735 | d28 | air |  |
| 29 | infinity | 2 | 1.5168 / 63.88 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.9613 | -1.01E-05 | -2.98E-08 | 1.59E-10 | 2.68E-13 |
| 4 | -0.7918 | -3.6E-06 | 8.87E-08 | 2.1E-10 | -2.3E-13 |
| 25 | 0 | 5.63E-05 | 4.89E-08 | -2.05E-09 | 3.5E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.31023 | mm | 0.0412 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 15.00257 | mm | 0.06 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 19.4 | mm | 0.0776 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.1 | mm | 0.02 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.1 | mm | 0.02 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.1 | mm | 0.02 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- F-numbers and angles: the patent prints the same numbers here as in its example 2.
