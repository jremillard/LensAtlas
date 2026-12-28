# Zoom lens, 8 elements, 2.69 to 7.8 mm, f/1.34 to 2.42

- lens: US8605365B2/table-9
- source: US8605365B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.69 to 7.8
- f_number: 1.34 to 2.42
- half_field_deg: 65.3 to 21.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 2.69 to 7.8 mm at f/1.34 to 2.42, with a half
field of 65.3 to 21.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d8 | d17 |
|---|---|---|---|---|---|---|
| 1 | 2.69 | 1.34 | 65.3 | 12.132 | 9.614 | 5.96175 |
| 2 | 7.8 | 2.42 | 21.9 | 1.909 | 1.582 | 13.993831 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.799 | 1 | 1.804 / 46.6 | element 1 |
| 2 | 9.066 | 3.02 | air |  |
| 3 | 16.832 | 0.99 | 1.7725 / 49.6 | element 2 |
| 4 | 6.954 | 4.97 | air |  |
| 5 | -17.319 | 0.8 | 1.51742 / 52.4 | element 3 |
| 6 | 10.634 | 2.71 | 1.84666 / 23.8 | element 4 |
| 7 | 79.205 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 9.476 | 2.05 | 1.618 / 63.4 | element 5 |
| 10 | 14.942 | 0.1 | air |  |
| 11 | 9.355 | 4.19 | 1.58636 / 60.9 | element 6, asphere |
| 12 | -88.878 | 0.5 | air | asphere |
| 13 | 31.041 | 0.8 | 1.84666 / 23.8 | element 7 |
| 14 | 6.681 | 4.46 | 1.51823 / 59 | element 8 |
| 15 | -13.041 | 1 | air |  |
| 16 | infinity | 2 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -5.863E-05 | 1.065E-06 | 8.561E-08 |
| 12 | 0 | 5.909E-04 | 2.565E-06 | 2.859E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.69 | mm | 0.0108 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.96 | mm | 0.0238 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 65.3 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 7.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.99 | mm | 0.056 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.9 deg, position 2 | 3.4 | mm | 0.068 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.98866), `ih_2` (calculated 2.9944): the printed height
  may be that of the image sensor, or a rounded field angle.
