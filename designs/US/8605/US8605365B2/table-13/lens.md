# Zoom lens, 8 elements, 2.65 to 7.9 mm, f/1.34 to 2.46

- lens: US8605365B2/table-13
- source: US8605365B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.65 to 7.9
- f_number: 1.34 to 2.46
- half_field_deg: 66.5 to 21.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 2.65 to 7.9 mm at f/1.34 to 2.46, with a half
field of 66.5 to 21.7 degrees. The table gives 2 positions.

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
| 1 | 2.65 | 1.34 | 66.5 | 12.549 | 9.677 | 5.842845 |
| 2 | 7.9 | 2.46 | 21.7 | 1.946 | 1.431 | 14.088892 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.033 | 1 | 1.804 / 46.6 | element 1 |
| 2 | 9.069 | 2.94 | air |  |
| 3 | 16.92 | 0.9 | 1.804 / 46.6 | element 2 |
| 4 | 7.01 | 4.98 | air |  |
| 5 | -17.008 | 0.8 | 1.51742 / 52.4 | element 3 |
| 6 | 10.842 | 2.71 | 1.84666 / 23.8 | element 4 |
| 7 | 100.82 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 9.414 | 2.08 | 1.618 / 63.4 | element 5 |
| 10 | 14.8 | 0.1 | air |  |
| 11 | 9.587 | 4.13 | 1.58636 / 60.9 | element 6, asphere |
| 12 | -55.852 | 0.5 | air | asphere |
| 13 | 27.555 | 0.8 | 1.84666 / 23.8 | element 7 |
| 14 | 6.162 | 4.55 | 1.51742 / 52.4 | element 8 |
| 15 | -13.905 | 1 | air |  |
| 16 | infinity | 2 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.074E-04 | 2.179E-07 | 6.344E-08 |
| 12 | 0 | 4.7E-04 | 1.434E-06 | 1.528E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.65 | mm | 0.0106 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.84 | mm | 0.0234 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 66.5 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 7.9 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.09 | mm | 0.0564 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.7 deg, position 2 | 3.4 | mm | 0.068 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.99363), `ih_2` (calculated 3.00456): the printed height
  may be that of the image sensor, or a rounded field angle.
