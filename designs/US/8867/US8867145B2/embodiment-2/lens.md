# Zoom lens, 12 elements, 14.399 to 40.518 mm, f/3.62 to 5.76

- lens: US8867145B2/embodiment-2
- source: US8867145B2
- example: Embodiment 2, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.399 to 40.518
- f_number: 3.62 to 5.76
- half_field_deg: 39.8 to 14.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus, and camera system". It has 12 elements and 2 aspheric surfaces. The focal length is
14.399 to 40.518 mm at f/3.62 to 5.76, with a half field of 39.8 to 14.65 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 14.3988 | 3.61905 | 39.8048 | 0.4 | 3.6995 | 11.3221 | 22.412557 |
| 2 | 24.1535 | 4.6735 | 24.2146 | 7.0992 | 3.1356 | 5.6721 | 31.223066 |
| 3 | 40.518 | 5.75507 | 14.6513 | 14.9969 | 4.0995 | 1.6 | 42.538168 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.8164 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 25.0484 | 5.7658 | 1.58913 / 61.3 | element 2 |
| 3 | -4281.8026 | d3 | air |  |
| 4 | 36.492 | 0.7 | 1.7725 / 49.6 | element 3 |
| 5 | 11.6337 | 3.9474 | air |  |
| 6 | -57.6933 | 0.7 | 1.83481 / 42.7 | element 4 |
| 7 | 12.3146 | 1.8499 | air |  |
| 8 | 15.6621 | 3.2811 | 1.84666 / 23.8 | element 5 |
| 9 | -73.3744 | d9 | air |  |
| 10 | -23.9944 | 0.7 | 1.8061 / 40.7 | element 6 |
| 11 | -303.0027 | d11 | air |  |
| 12 | 252.0027 | 1.454 | 1.6968 / 55.5 | element 7 |
| 13 | -50.9381 | 1.5 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 16.3683 | 3.1447 | 1.713 / 53.9 | element 8 |
| 16 | -13.1258 | 0.7 | 1.8061 / 33.3 | element 9 |
| 17 | 216.7887 | 5.1543 | air |  |
| 18 | 28.7068 | 0.7 | 1.713 / 53.9 | element 10 |
| 19 | 8.0254 | 5.9113 | 1.48749 / 70.4 | element 11 |
| 20 | -18.7727 | 2.8697 | air |  |
| 21 | -13.2799 | 1.5 | 1.52996 / 55.8 | element 12, asphere |
| 22 | -18.4136 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 21 | 0 | -2.02386E-04 | 1.6065E-06 | 2.25837E-08 |
| 22 | 0 | -1.85067E-04 | 1.44344E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3988 | mm | 0.0576 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.41253 | mm | 0.0897 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.8048 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 24.1535 | mm | 0.0966 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.22306 | mm | 0.125 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 40.518 | mm | 0.162 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.53823 | mm | 0.17 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
