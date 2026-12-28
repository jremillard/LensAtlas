# Zoom lens, 15 elements, 20.61 to 67.91 mm, f/4.12

- lens: US12574644B2/example-7
- source: US12574644B2
- example: Example 7, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 67.91
- f_number: 4.12
- half_field_deg: 43.82 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 8 aspheric surfaces. The focal length is 20.61 to 67.91 mm at f/4.12, with a half field
of 43.82 to 17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d14 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.61 | 4.12 | 43.82 | 0.8 | 19.24 | 8.01 | 3.44 | 13.92 | 14.51 |
| 2 | 36.05 | 4.12 | 30.955 | 13 | 9.31 | 4.74 | 2.34 | 18.29 | 24.53 |
| 3 | 67.91 | 4.12 | 17.65 | 32.49 | 2 | 2.93 | 2.3 | 20.14 | 39.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.298 | 1.7 | 1.94595 / 18 | element 1 |
| 2 | 57.006 | 7.45 | 1.64 / 60.2 | element 2 |
| 3 | 835.904 | d3 | air |  |
| 4 | 312.067 | 1.3 | 1.7725 / 49.6 | element 3 |
| 5 | 14.7 | 7.95 | air |  |
| 6 | -59.488 | 1.3 | 1.85135 / 40.1 | element 4, asphere |
| 7 | -500 | 0.2 | air | asphere |
| 8 | 67.968 | 3.51 | 1.85478 / 24.8 | element 5 |
| 9 | -55.349 | 1.47 | air |  |
| 10 | -26.244 | 1 | 1.61997 / 63.9 | element 6 |
| 11 | -98.154 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 27.61 | 4.26 | 1.6935 / 53.2 | element 7, asphere |
| 14 | 72.458 | d14 | air | asphere |
| 15 | 21.103 | 1.5 | 1.93486 / 33.3 | element 8 |
| 16 | 13.928 | 5.25 | 1.497 / 81.6 | element 9 |
| 17 | 80.672 | 2.25 | air |  |
| 18 | -71.782 | 1 | 1.87267 / 26.4 | element 10 |
| 19 | 158.656 | 2.47 | 1.56354 / 52.5 | element 11 |
| 20 | -55.238 | 0.26 | air |  |
| 21 | 27.854 | 5.9 | 1.4971 / 81.6 | element 12, asphere |
| 22 | -22.458 | d22 | air | asphere |
| 23 | -55.316 | 1.63 | 1.94595 / 18 | element 13 |
| 24 | -36.692 | 1.22 | air |  |
| 25 | -81.287 | 1 | 1.76802 / 49.2 | element 14, asphere |
| 26 | 32.006 | d26 | air | asphere |
| 27 | -62.487 | 1 | 1.84666 / 23.8 | element 15 |
| 28 | -83.559 | d28 | air |  |
| 29 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.0238E-05 | -3.17228E-07 | 1.41243E-09 | -3.91512E-12 |
| 7 | 0 | 2.24112E-05 | -3.19988E-07 | 1.16417E-09 | -3.60639E-12 |
| 13 | 0 | -1.25167E-05 | 4.26745E-08 | 5.22711E-12 | 0 |
| 14 | 0 | -4.80651E-06 | 5.00659E-08 | 1.8417E-10 | -2.21615E-13 |
| 21 | 0 | -3.09834E-05 | 4.05707E-09 | -9.65635E-11 | 0 |
| 22 | 0 | 2.05093E-05 | -4.07156E-08 | -1.75395E-10 | 0 |
| 25 | 0 | 7.06252E-06 | -1.27692E-07 | 2.4313E-10 | 0 |
| 26 | 0 | 1.29028E-05 | -1.06178E-07 | 2.1729E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0824 | printed | TABLE-US-00031 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.82 deg, position 1 | 19.78 | mm | 0.396 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 36.05 | mm | 0.144 | printed | TABLE-US-00031 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.955 deg, position 2 | 21.63 | mm | 0.433 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 67.91 | mm | 0.272 | printed | TABLE-US-00031 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.65 deg, position 3 | 21.61 | mm | 0.432 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
- **Doubtful values** `ih_1` (calculated 17.2774), `ih_3` (calculated 22.8404): the printed height
  is that without distortion.
