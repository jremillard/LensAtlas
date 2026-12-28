# Zoom lens, 8 elements, 5.143 to 24.269 mm, f/3.29 to 5.65

- lens: US8462442B2/embodiment-1
- source: US8462442B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.143 to 24.269
- f_number: 3.29 to 5.65
- half_field_deg: 39.72 to 9.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.143 to 24.269 mm at f/3.29 to 5.65,
with a half field of 39.72 to 9.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1431 | 3.29015 | 39.7157 | 0.5 | 14.3643 | 1.95 | 5.4231 | 0.506064 |
| 2 | 11.1843 | 4.01644 | 18.5745 | 7.4045 | 5.4342 | 5.084 | 5.862 | 0.489956 |
| 3 | 24.2692 | 5.64694 | 9.0447 | 13.6271 | 1.45 | 13.7078 | 2.4927 | 0.491864 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.88697 | 0.7 | 2.14422 / 17.5 | element 1 |
| 2 | 33.61269 | 2.7 | 1.883 / 40.8 | element 2 |
| 3 | -78.62344 | d3 | air | asphere |
| 4 | -29.6144 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.38671 | 0.9697 | air | asphere |
| 6 | 7.60867 | 1.7 | 2.0017 / 20.6 | element 4 |
| 7 | 17.83321 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.83218 | 2.5 | 1.85976 / 40.6 | element 5, asphere |
| 10 | -20.78204 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | 4.18088 | 0.6 | air |  |
| 12 | 23.22285 | 1.7 | 1.883 / 40.8 | element 7 |
| 13 | -15.2763 | d13 | air |  |
| 14 | -136.7389 | 1.8 | 1.8042 / 46.5 | element 8, asphere |
| 15 | -15.1735 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 9.4658E-06 | 9.24959E-08 | -1.94161E-09 | 1.28468E-11 |
| 4 | 0 | 1.90757E-04 | -2.48139E-06 | 2.09358E-08 | -1.46592E-10 |
| 5 | -3.89389 | 2.6095E-03 | -6.64984E-05 | 1.90753E-06 | -2.68626E-08 |
| 9 | -0.322756 | -2.20274E-04 | 5.00961E-06 | -3.55501E-07 | 2.49143E-07 |
| 14 | 0 | -1.11027E-04 | 2.59208E-05 | -1.40393E-06 | 3.02037E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1431 | mm | 0.0206 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50614 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.7157 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 11.1843 | mm | 0.0447 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4901 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.5745 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 24.2692 | mm | 0.0971 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49206 | mm | 0.0121 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.0447 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
