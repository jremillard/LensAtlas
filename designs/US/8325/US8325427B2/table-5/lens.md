# Zoom lens, 7 elements, 3.5 to 10.5 mm, f/1.9 to 3.5

- lens: US8325427B2/table-5
- source: US8325427B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5 to 10.5
- f_number: 1.9 to 3.5
- half_field_deg: 57.2 to 18.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system". It has 7
elements and 4 aspheric surfaces. The focal length is 3.5 to 10.5 mm at f/1.9 to 3.5, with a half
field of 57.2 to 18.5 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.5 | 1.9 | 57.2 | 11.528 | 8.398 | 3.916221 |
| 2 | 6.1 | 2.3 | 31.9 | 2.894 | 5.65 | 6.664319 |
| 3 | 10.5 | 3.5 | 18.5 | 1.124 | 0.999 | 11.31518 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.785 | 0.8 | 1.816 / 46.6 | element 1 |
| 2 | 6.888 | 4.325 | air |  |
| 3 | -60.025 | 0.8 | 1.757 / 47.7 | element 2 |
| 4 | 11.183 | 0.469 | air |  |
| 5 | 10.702 | 2.376 | 1.84666 / 23.8 | element 3 |
| 6 | 49.256 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 13.527 | 1.619 | 1.65 / 60.7 | element 4, asphere |
| 9 | -35.528 | 0.1 | air | asphere |
| 10 | 6.638 | 2.434 | 1.51742 / 52.2 | element 5 |
| 11 | -56.869 | 3.533 | 1.80518 / 25.5 | element 6 |
| 12 | 5.386 | 1.424 | air |  |
| 13 | 8.198 | 2.517 | 1.61545 / 59.5 | element 7, asphere |
| 14 | -21.145 | 1.26 | air | asphere |
| 15 | infinity | 1 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -0.394 | -1.28E-04 | -6.416E-06 | -1.151E-06 | 8.412E-08 | -4.247E-10 |
| 9 | 1.094 | -5.724E-05 | -1.788E-05 | 7.279E-07 | -4.153E-08 | 2.25E-09 |
| 13 | 0.164 | -4.773E-04 | -2.736E-05 | -7.76E-07 | -2.677E-08 | -8.824E-10 |
| 14 | 19.785 | 2.837E-04 | -2.564E-05 | 4.84E-06 | -6.551E-07 | 2.301E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.84 | mm | 0.0234 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.2 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 6.1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.58 | mm | 0.0343 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.9 deg, position 2 | 3.4 | mm | 0.068 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 10.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.24 | mm | 0.053 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 18.5 deg, position 3 | 3.4 | mm | 0.068 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
