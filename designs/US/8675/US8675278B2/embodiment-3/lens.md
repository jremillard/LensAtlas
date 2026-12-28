# Zoom lens, 11 elements, 4.55 to 81.01 mm, f/3.6 to 6

- lens: US8675278B2/embodiment-3
- source: US8675278B2
- example: Numerical Embodiment 3, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 81.01
- f_number: 3.6 to 6
- half_field_deg: 43.8 to 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 11
elements and 8 aspheric surfaces. The focal length is 4.55 to 81.01 mm at f/3.6 to 6, with a half
field of 43.8 to 2.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.6 | 43.8 | 0.406 | 16.172 | 6.521 | 3.343 | 0.5922 |
| 2 | 19 | 5 | 11.4 | 15.463 | 5.461 | 9.821 | 8.994 | 0.595217 |
| 3 | 81.01 | 6 | 2.9 | 27.615 | 0.9 | 18.997 | 2.675 | 0.586988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.385 | 0.9 | 2.00069 / 25.5 | element 1 |
| 2 | 23.914 | 0.193 | air |  |
| 3 | 24.169 | 3.449 | 1.4586 / 90.2 | element 2 |
| 4 | -5256.652 | 0.1 | air |  |
| 5 | 28.77 | 2.315 | 1.59282 / 68.6 | element 3 |
| 6 | 100.708 | d6 | air |  |
| 7 | 49.725 | 0.7 | 1.85135 / 40.1 | element 4, asphere |
| 8 | 5.397 | 2.544 | air |  |
| 9 | -33.259 | 0.7 | 1.72916 / 54.7 | element 5 |
| 10 | 9.886 | 0.1 | air |  |
| 11 | 7.759 | 1.631 | 2.00272 / 19.3 | element 6, asphere |
| 12 | 19.234 | d12 | air | asphere |
| 13 | infinity | 0.6 | air | stop |
| 14 | 5.603 | 1.929 | 1.497 / 81.6 | element 7, asphere |
| 15 | -13.345 | 0.1 | air | asphere |
| 16 | 5.649 | 0.984 | 1.5168 / 64.2 | element 8 |
| 17 | 6.76 | 0.5 | 2.00069 / 25.5 | element 9 |
| 18 | 4.108 | d18 | air |  |
| 19 | 13.643 | 2.365 | 1.54358 / 55.7 | element 10, asphere |
| 20 | -11.421 | 0.1 | air | asphere |
| 21 | -13.735 | 0.7 | 1.60641 / 27.2 | element 11, asphere |
| 22 | -751.067 | d22 | air |  |
| 23 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.56 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 5.852E-05 | -4.608E-06 | 4.828E-08 | 0 |
| 11 | 0 | -3.453E-04 | -3.329E-05 | 2.48E-06 | -3.847E-08 |
| 12 | 0 | -2.434E-04 | -3.781E-05 | 3.12E-06 | -5.9E-08 |
| 14 | -1 | -3.328E-05 | -6.212E-06 | 4.129E-06 | -3.858E-07 |
| 15 | 0 | 2.419E-04 | 2.412E-05 | -1.614E-06 | 0 |
| 19 | 0 | -2.825E-04 | 4.947E-05 | -4.111E-06 | 8.523E-08 |
| 20 | 0 | 2.756E-03 | -1.762E-04 | 1.763E-06 | 6.352E-08 |
| 21 | 0 | 2.669E-03 | -1.955E-04 | 4.627E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.8 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0095 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.4 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 81.01 | mm | 0.324 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0405 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.9 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_3` (calculated 4.19617): the printed height may be that of the image
  sensor, or a rounded field angle.
