# Zoom lens, 6 elements, 24.5 to 35.5 mm, f/9.41 to 11

- lens: US12174356B2/table-8
- source: US12174356B2
- example: Table 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.5 to 35.5
- f_number: 9.41 to 11
- half_field_deg: 26.84 to 21.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image capturing apparatus
including the same". It has 6 elements and 2 aspheric surfaces. The focal length is 24.5 to 35.5 mm
at f/9.41 to 11, with a half field of 26.84 to 21.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 24.5 | 9.41 | 26.84 | 28.8 | 1.5 | 36.7 |
| 2 | 26.73 | 9.73 | 27.07 | 24.69 | 1.52 | 38.07 |
| 3 | 35.5 | 11 | 21.05 | 13.57 | 1.59 | 43.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.077 | 1 | 1.48749 / 70.2 | element 1 |
| 2 | 11.855 | 6.1 | air |  |
| 3 | -46.388 | 1.7 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 66.382 | 0.4 | air |  |
| 5 | 18.651 | 2.51 | 1.51742 / 52.4 | element 3 |
| 6 | 49.111 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 38.354 | 1.54 | 1.497 / 81.5 | element 4 |
| 9 | -53.188 | 1.47 | air |  |
| 10 | 8.415 | 1.67 | 1.56732 / 42.8 | element 5 |
| 11 | 27.462 | d11 | air |  |
| 12 | 15.014 | 0.6 | 1.82115 / 24.1 | element 6 |
| 13 | 7.963 | d13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.68514E-07 | 3.76986E-08 | -7.83455E-10 | 4.73817E-12 |
| 13 | 0 | 1.28808E-04 | -1.62031E-05 | 3.98366E-06 | -2.76591E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.098 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.7 | mm | 0.147 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 26.84 deg, position 1 | 12.4 | mm | 0.248 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 26.73 | mm | 0.107 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.07 | mm | 0.152 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.07 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 35.5 | mm | 0.142 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.53 | mm | 0.174 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 21.05 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 11.6086), `ih_2` (calculated 12.9124): the printed height
  is that without distortion.
