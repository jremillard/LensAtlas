# Zoom lens, 11 elements, 18.57 to 53.41 mm, f/4.12 to 5.71

- lens: US11073684B2/data-3
- source: US11073684B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.57 to 53.41
- f_number: 4.12 to 5.71
- half_field_deg: 36.34 to 14.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and one aspheric surface. The focal length is 18.57 to 53.41
mm at f/4.12 to 5.71, with a half field of 36.34 to 14.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d12 | d14 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.57 | 4.12 | 36.34 | 0.92 | 21.93 | 4.07 | 2.21 | 1.29 |
| 2 | 34.92 | 4.93 | 21.36 | 16.52 | 8.73 | 4.14 | 2.14 | 11.18 |
| 3 | 53.41 | 5.71 | 14.35 | 26.85 | 3.4 | 4.63 | 1.65 | 19.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.149 | 1.6 | 1.80518 / 25.4 | element 1 |
| 2 | 35.132 | 6.92 | 1.60311 / 60.6 | element 2 |
| 3 | 266.045 | d3 | air |  |
| 4 | 38.823 | 1 | 1.91082 / 35.3 | element 3 |
| 5 | 11.173 | 6.6 | air |  |
| 6 | -54.453 | 0.85 | 1.6968 / 55.5 | element 4 |
| 7 | 24.324 | 0.21 | air |  |
| 8 | 19.094 | 3.98 | 1.85478 / 24.8 | element 5 |
| 9 | 532.538 | d9 | air |  |
| 10 | infinity | 2.75 | air | stop |
| 11 | 387.889 | 1.51 | 1.48749 / 70.2 | element 6 |
| 12 | -32.737 | d12 | air |  |
| 13 | -23.815 | 0.68 | 1.7725 / 49.6 | element 7 |
| 14 | -547.091 | d14 | air |  |
| 15 | 14.949 | 4.35 | 1.59522 / 67.7 | element 8 |
| 16 | -65.249 | 0.2 | air |  |
| 17 | 18.168 | 4 | 1.72 / 50.2 | element 9 |
| 18 | -29.9 | 0.65 | 1.91082 / 35.3 | element 10 |
| 19 | 17.833 | 1.22 | air |  |
| 20 | 54 | 1.7 | 1.5311 / 55.9 | element 11 |
| 21 | -153.32 | d21 | air | asphere |
| 22 | infinity | 35.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 21 | 0 | 1.61053E-04 | 7.9223E-07 | 1.89252E-08 | -2.39009E-10 | 3.7686E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.57 | mm | 0.0743 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.5 | mm | 0.142 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.34 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 34.92 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.5 | mm | 0.142 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.36 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 53.41 | mm | 0.214 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.5 | mm | 0.142 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.35 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 13.0131), `ih_2` (calculated 13.952), `ih_3` (calculated
  14.0665): the printed height is that without distortion.
