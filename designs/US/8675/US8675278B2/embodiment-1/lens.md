# Zoom lens, 12 elements, 4.5 to 81 mm, f/3.6 to 6

- lens: US8675278B2/embodiment-1
- source: US8675278B2
- example: Numerical Embodiment 1, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 81
- f_number: 3.6 to 6
- half_field_deg: 44.2 to 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 12
elements and 7 aspheric surfaces. The focal length is 4.5 to 81 mm at f/3.6 to 6, with a half field
of 44.2 to 2.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 3.6 | 44.2 | 0.4 | 15.965 | 5.652 | 3.827 | 0.591674 |
| 2 | 19 | 5 | 11.5 | 15.22 | 5.066 | 8.434 | 10.2 | 0.594229 |
| 3 | 81 | 6 | 2.9 | 27.605 | 1.051 | 18.949 | 2.001 | 0.601552 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.718 | 0.85 | 2.001 / 29.1 | element 1 |
| 2 | 25.114 | 0.229 | air |  |
| 3 | 25.925 | 3.3 | 1.435 / 95 | element 2 |
| 4 | -6882.285 | 0.1 | air |  |
| 5 | 25.493 | 2.65 | 1.59282 / 68.6 | element 3 |
| 6 | 199.262 | d6 | air |  |
| 7 | 97.32 | 0.7 | 1.83481 / 42.7 | element 4 |
| 8 | 5.594 | 2.6 | air |  |
| 9 | -17.397 | 0.7 | 1.755 / 52.3 | element 5 |
| 10 | 8.036 | 0.1 | air |  |
| 11 | 7.275 | 1.92 | 1.82115 / 24.1 | element 6, asphere |
| 12 | -1000 | d12 | air | asphere |
| 13 | infinity | 0.6 | air | stop |
| 14 | 7.742 | 1.28 | 1.59201 / 67 | element 7, asphere |
| 15 | -49.584 | 0.1 | air | asphere |
| 16 | 6.842 | 1.6 | 1.497 / 81.6 | element 8 |
| 17 | -16.81 | 0.65 | 1.90366 / 31.3 | element 9 |
| 18 | -40.539 | 0.1 | air |  |
| 19 | 8.943 | 0.6 | 1.91082 / 35.2 | element 10 |
| 20 | 4.195 | d20 | air |  |
| 21 | 12.526 | 2.46 | 1.54358 / 55.7 | element 11, asphere |
| 22 | -13.493 | 0.1 | air | asphere |
| 23 | -12.518 | 0.7 | 1.60641 / 27.2 | element 12, asphere |
| 24 | -81.176 | d24 | air |  |
| 25 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.56 | air |  |
| 27 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.256E-04 | -1.086E-05 | 6.229E-07 | -1.204E-08 |
| 12 | 0 | -2.53E-05 | -1.826E-06 | 3.07E-07 | 0 |
| 14 | -1 | -9.41E-05 | 1.106E-05 | -1.277E-06 | -1.31E-07 |
| 15 | 0 | 1.956E-05 | 1.987E-05 | -3.049E-06 | 0 |
| 21 | 0 | -1.644E-04 | 2.742E-05 | -2.153E-06 | 5.474E-08 |
| 22 | 0 | 1.804E-03 | -1.278E-04 | 8.715E-07 | 5.781E-08 |
| 23 | 0 | 1.804E-03 | -1.386E-04 | 2.779E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.2 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0095 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.5 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 81 | mm | 0.324 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0405 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.9 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih_3` (calculated 4.21467): the printed height may be that of the image
  sensor, or a rounded field angle.
