# Zoom lens, 16 elements, 20.61 to 67.91 mm, f/4.12

- lens: US12574644B2/example-13
- source: US12574644B2
- example: Example 13, TABLE-US-00061 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 67.91
- f_number: 4.12
- half_field_deg: 43.85 to 17.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 8 aspheric surfaces. The focal length is 20.61 to 67.91 mm at f/4.12, with a half field
of 43.85 to 17.66 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d14 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.61 | 4.12 | 43.855 | 0.8 | 17.65 | 7.91 | 3.19 | 4.83 | 15.34 |
| 2 | 35.1 | 4.12 | 31.53 | 12.02 | 9.03 | 4.62 | 2.3 | 9.02 | 25.03 |
| 3 | 67.91 | 4.12 | 17.655 | 33.4 | 2 | 2.01 | 2.69 | 11.24 | 38.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.37 | 1.7 | 1.94595 / 18 | element 1 |
| 2 | 55.751 | 7.39 | 1.64 / 60.2 | element 2 |
| 3 | 406.601 | d3 | air |  |
| 4 | 152.916 | 1.3 | 1.7725 / 49.6 | element 3 |
| 5 | 14.958 | 7.84 | air |  |
| 6 | -132.021 | 1 | 1.77002 / 49.4 | element 4, asphere |
| 7 | 36.856 | 0.2 | air | asphere |
| 8 | 29.493 | 4.64 | 1.77047 / 29.7 | element 5 |
| 9 | -65.485 | 1.41 | air |  |
| 10 | -30.699 | 0.9 | 1.497 / 81.6 | element 6 |
| 11 | 1260.631 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 27.26 | 2.87 | 1.6935 / 53.2 | element 7, asphere |
| 14 | 70.183 | d14 | air | asphere |
| 15 | 25.777 | 1.3 | 1.8707 / 40.7 | element 8 |
| 16 | 13.5 | 6 | 1.59349 / 67 | element 9 |
| 17 | 216.196 | 1.81 | air |  |
| 18 | 143.475 | 3.02 | 1.59282 / 68.6 | element 10 |
| 19 | -35.93 | 0.9 | 1.73037 / 32.2 | element 11 |
| 20 | 122.988 | 1.82 | air |  |
| 21 | 30.759 | 6.2 | 1.4971 / 81.6 | element 12, asphere |
| 22 | -19.698 | d22 | air | asphere |
| 23 | -93.436 | 2.17 | 1.85478 / 24.8 | element 13 |
| 24 | -34.291 | 0.38 | air |  |
| 25 | -33.054 | 1 | 1.77002 / 49.4 | element 14, asphere |
| 26 | 40.969 | d26 | air | asphere |
| 27 | 107.798 | 3.35 | 1.497 / 81.6 | element 15 |
| 28 | -135.326 | 5.63 | air |  |
| 29 | -28.271 | 1 | 1.64 / 60.2 | element 16 |
| 30 | -55.581 | d30 | air |  |
| 31 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.99165E-06 | -2.37679E-08 | 3.86666E-11 | 0 |
| 7 | 0 | -1.16328E-06 | -3.28239E-08 | -6.30053E-11 | 0 |
| 13 | 0 | -1.02247E-05 | 6.37612E-08 | 3.68381E-10 | -1.71654E-13 |
| 14 | 0 | -3.32252E-06 | 8.10131E-08 | 5.22332E-10 | 0 |
| 21 | 0 | -3.31923E-05 | -1.8474E-08 | 1.44535E-10 | 0 |
| 22 | 0 | 1.69633E-05 | -4.06098E-09 | -1.66768E-10 | 0 |
| 25 | 0 | 2.45643E-05 | -8.69498E-08 | -9.23112E-11 | 0 |
| 26 | 0 | 2.60724E-05 | -1.0388E-07 | 4.222E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0824 | printed | TABLE-US-00061 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.855 deg, position 1 | 19.8 | mm | 0.396 | printed | TABLE-US-00061 or the text next to it |
| f_2 | focal length | position 2 | 35.1 | mm | 0.14 | printed | TABLE-US-00061 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.53 deg, position 2 | 21.54 | mm | 0.431 | printed | TABLE-US-00061 or the text next to it |
| f_3 | focal length | position 3 | 67.91 | mm | 0.272 | printed | TABLE-US-00061 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.655 deg, position 3 | 21.62 | mm | 0.432 | printed | TABLE-US-00061 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
- **Doubtful values** `ih_1` (calculated 17.2863), `ih_3` (calculated 22.392): the printed height is
  that without distortion.
