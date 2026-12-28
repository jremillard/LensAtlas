# Zoom lens, 9 elements, 4.617 to 43.112 mm, f/3.61 to 6.11

- lens: US8014079B2/table-5
- source: US8014079B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.617 to 43.112
- f_number: 3.61 to 6.11
- half_field_deg: 40.25 to 4.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 4 aspheric surfaces. The focal length is 4.617 to 43.112 mm at f/3.61 to 6.11,
with a half field of 40.25 to 4.99 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6175 | 3.60832 | 40.2454 | 0.3 | 14.2762 | 6.0866 | 2.4999 | 0.914574 |
| 2 | 14.1211 | 5.11154 | 15.2624 | 7.2677 | 4.5263 | 8.0162 | 7.6366 | 0.945564 |
| 3 | 43.1119 | 6.10735 | 4.988 | 17.0255 | 1.3 | 17.9879 | 4.5314 | 1.006726 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.1772 | 0.5 | 1.84666 / 23.8 | element 1 |
| 2 | 12.8204 | 3.398 | 1.58332 / 59.1 | element 2 |
| 3 | -1040.0353 | d3 | air | asphere |
| 4 | 49.0579 | 0.3 | 1.8047 / 41 | element 3 |
| 5 | 4.7033 | 2.7638 | air |  |
| 6 | -12.7714 | 0.3 | 1.74993 / 45.4 | element 4 |
| 7 | 20.3646 | 0.1424 | air |  |
| 8 | 12.6771 | 1.1316 | 1.99537 / 20.7 | element 5 |
| 9 | -161.4051 | d9 | air | asphere |
| 10 | infinity | 0.4 | air | stop |
| 11 | 4.3881 | 1.958 | 1.51742 / 52.1 | element 6 |
| 12 | -21.7175 | 0.5292 | air |  |
| 13 | 6.6734 | 0.9875 | 1.684 / 31.3 | element 7, asphere |
| 14 | 27.4309 | 0.4098 | 1.99537 / 20.7 | element 8 |
| 15 | 4.9369 | d15 | air |  |
| 16 | 10.4469 | 1.6647 | 1.5161 / 63.4 | element 9, asphere |
| 17 | 41.1291 | d17 | air |  |
| 18 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 7.60331E-06 | -1.40064E-08 | 5.18064E-12 |
| 9 | 0 | -7.53498E-05 | 5.33523E-06 | -1.30091E-07 |
| 13 | 0 | -2.27244E-03 | -1.03594E-04 | -1.57293E-05 |
| 16 | 0 | -6.83863E-05 | 1.6008E-06 | -1.5013E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6175 | mm | 0.0185 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.91458 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.2454 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 14.1211 | mm | 0.0565 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.94559 | mm | 0.00706 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 43.1119 | mm | 0.172 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.00687 | mm | 0.0216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
