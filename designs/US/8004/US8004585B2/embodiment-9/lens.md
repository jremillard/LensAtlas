# Zoom lens, 14 elements, 14.4 to 43.971 mm, f/3.61 to 5.32

- lens: US8004585B2/embodiment-9
- source: US8004585B2
- example: Embodiment 9, TABLE-US-00034 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 43.971
- f_number: 3.61 to 5.32
- half_field_deg: 40.51 to 13.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and one aspheric surface. The focal length is 14.4
to 43.971 mm at f/3.61 to 5.32, with a half field of 40.51 to 13.77 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.3999 | 3.60603 | 40.5114 | 0.5 | 3.2373 | 10.9135 | 5.1918 | 25.095315 |
| 2 | 25.1622 | 4.55238 | 23.8476 | 11.2352 | 3.3918 | 6.1013 | 2.6745 | 31.532484 |
| 3 | 43.9705 | 5.32062 | 13.7742 | 22.4826 | 4.1968 | 2.5999 | 2 | 38.417723 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.5735 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 24.3909 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 24.3909 | 8.2125 | 1.72916 / 54.7 | element 3 |
| 4 | 112.4975 | d4 | air |  |
| 5 | 29.4623 | 0.7 | 1.883 / 40.8 | element 4 |
| 6 | 8.553 | 3.9078 | air |  |
| 7 | 49.0816 | 0.7 | 1.8042 / 46.5 | element 5 |
| 8 | 14.9017 | 0.1502 | air |  |
| 9 | 11.2282 | 2.6686 | 1.88627 / 20.9 | element 6 |
| 10 | 38.1757 | d10 | air |  |
| 11 | -21.5774 | 0.8 | 1.8042 / 46.5 | element 7 |
| 12 | -208.5869 | d12 | air |  |
| 13 | infinity | 0.8 | air | stop |
| 14 | 38.6238 | 2.5533 | 1.65741 / 58.1 | element 8 |
| 15 | -8.4683 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | -8.4683 | 0.7 | 1.81573 / 36.6 | element 10 |
| 17 | -20.6478 | 2 | air |  |
| 18 | -49.3702 | 0.8 | 1.72916 / 54.7 | element 11 |
| 19 | -275.2812 | d19 | air |  |
| 20 | 72.1545 | 2.176 | 1.73185 / 54.3 | element 12, asphere |
| 21 | -31.3214 | 0.1501 | air |  |
| 22 | 16.938 | 4.3226 | 1.48749 / 70.4 | element 13 |
| 23 | -23.2245 | 0.1 | air |  |
| 24 | 56.1128 | 0.8 | 1.8173 / 35.6 | element 14 |
| 25 | 12.1813 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | -6.87649E-05 | 1.14968E-07 | -4.14869E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3999 | mm | 0.0576 | printed | TABLE-US-00034 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25.09499 | mm | 0.1 | printed | TABLE-US-00034 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.5114 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00034 or the text next to it |
| f_2 | focal length | position 2 | 25.1622 | mm | 0.101 | printed | TABLE-US-00034 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.53207 | mm | 0.126 | printed | TABLE-US-00034 or the text next to it |
| f_3 | focal length | position 3 | 43.9705 | mm | 0.176 | printed | TABLE-US-00034 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.41726 | mm | 0.154 | printed | TABLE-US-00034 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
