# Zoom lens, 12 elements, 14.399 to 43.414 mm, f/3.61 to 5.52

- lens: US8867145B2/embodiment-4
- source: US8867145B2
- example: Embodiment 4, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.399 to 43.414
- f_number: 3.61 to 5.52
- half_field_deg: 39.83 to 13.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus, and camera system". It has 12 elements and 3 aspheric surfaces. The focal length is
14.399 to 43.414 mm at f/3.61 to 5.52, with a half field of 39.83 to 13.89 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 14.3994 | 3.61279 | 39.8262 | 0.4 | 3.47 | 11.9146 | 22.772075 |
| 2 | 25.0028 | 4.82536 | 23.84 | 6.9522 | 3.2891 | 5.5087 | 32.983298 |
| 3 | 43.4142 | 5.52388 | 13.8944 | 18.4058 | 4.17 | 1.6 | 43.358252 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.5886 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 24.7302 | 1.6827 | air |  |
| 3 | 24.9068 | 5.6052 | 1.58913 / 61.3 | element 2 |
| 4 | 647.4525 | d4 | air |  |
| 5 | 38.7823 | 0.7 | 1.7725 / 49.6 | element 3 |
| 6 | 8.5964 | 5.02 | air |  |
| 7 | -70.8856 | 0.7 | 1.7725 / 49.6 | element 4 |
| 8 | 20.1781 | 0.15 | air |  |
| 9 | 14.5251 | 2.9205 | 1.84666 / 23.8 | element 5 |
| 10 | -363.3293 | d10 | air |  |
| 11 | -24.3507 | 0.7 | 1.8061 / 40.7 | element 6 |
| 12 | -108.6299 | d12 | air |  |
| 13 | 111.7059 | 1.5 | 1.52996 / 55.8 | element 7, asphere |
| 14 | -60.4786 | 1.5 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 17.8127 | 3.2181 | 1.62041 / 60.3 | element 8 |
| 17 | -12.7174 | 0.7 | 1.8061 / 33.3 | element 9 |
| 18 | -103.5257 | 6.483 | air |  |
| 19 | 97.5207 | 1.906 | 1.52996 / 55.8 | element 10, asphere |
| 20 | -130.5585 | 2.9087 | air | asphere |
| 21 | 16.8141 | 3.2985 | 1.48749 / 70.4 | element 11 |
| 22 | -21.3863 | 0.9136 | air |  |
| 23 | -13.4282 | 0.8 | 1.7725 / 49.6 | element 12 |
| 24 | -77.4117 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.13941E-05 | 1.5334E-07 | -2.82359E-10 | 0 |
| 19 | 0 | 4.63655E-04 | -1.84239E-07 | 5.83649E-08 | -3.63492E-10 |
| 20 | 0 | 4.46471E-04 | 8.56266E-07 | 5.42542E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3994 | mm | 0.0576 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.77225 | mm | 0.0911 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.8262 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 25.0028 | mm | 0.1 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.98361 | mm | 0.132 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 43.4142 | mm | 0.174 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.35881 | mm | 0.173 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
