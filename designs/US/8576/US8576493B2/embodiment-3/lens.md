# Zoom lens, 9 elements, 14.4 to 41.04 mm, f/3.61 to 5.97

- lens: US8576493B2/embodiment-3
- source: US8576493B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 41.04
- f_number: 3.61 to 5.97
- half_field_deg: 40.06 to 14.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 4 aspheric surfaces. The focal length is 14.4 to
41.04 mm at f/3.61 to 5.97, with a half field of 40.06 to 14.91 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d18 |
|---|---|---|---|---|---|---|
| 1 | 14.3996 | 3.6051 | 40.0638 | 6.4766 | 27.6769 | 27.546043 |
| 2 | 24.3061 | 4.70026 | 24.68 | 7.7789 | 11.485 | 39.824898 |
| 3 | 41.0397 | 5.97444 | 14.9109 | 6.3814 | 2.7904 | 59.749554 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.914 | 1.3 | 1.58913 / 61.3 | element 1 |
| 2 | 12.9504 | 6.2048 | air |  |
| 3 | 33.2738 | 1.4811 | 1.5436 / 56 | element 2 |
| 4 | 15.5887 | 3.2505 | air | asphere |
| 5 | 22.983 | 3.6854 | 1.6074 / 27 | element 3 |
| 6 | 135.4664 | d6 | air | asphere |
| 7 | -21.7094 | 1 | 1.58913 / 61.3 | element 4 |
| 8 | -49.9483 | d8 | air |  |
| 9 | 17.8706 | 3.4505 | 1.6082 / 57.8 | element 5, asphere |
| 10 | -63.2247 | 0.4049 | air | asphere |
| 11 | infinity | 1.711 | air | stop |
| 12 | 127.0567 | 0.8 | 1.72342 / 38 | element 6 |
| 13 | 11.3526 | 4.7235 | 1.60729 / 59.5 | element 7 |
| 14 | -20.825 | 0.5082 | air |  |
| 15 | 154.8663 | 0.8 | 1.744 / 44.8 | element 8 |
| 16 | 15.0291 | 6.1233 | air |  |
| 17 | 31.239 | 2.1997 | 1.53315 / 58.1 | element 9 |
| 18 | 715.2375 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -3.8569E-05 | -3.5804E-07 | 2.74548E-10 | -7.96554E-12 |
| 6 | 0 | -1.0009E-05 | 1.41498E-07 | -4.01456E-10 | 1.4055E-12 |
| 9 | 0 | -5.29022E-05 | -1.13392E-07 | -9.06681E-09 | -1.51815E-10 |
| 10 | 0 | 1.79136E-05 | -1.59267E-07 | -1.1767E-08 | -9.67804E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3996 | mm | 0.0576 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.54562 | mm | 0.11 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.0638 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 24.3061 | mm | 0.0972 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.82417 | mm | 0.159 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.68 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 41.0397 | mm | 0.164 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.74814 | mm | 0.239 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.9109 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
