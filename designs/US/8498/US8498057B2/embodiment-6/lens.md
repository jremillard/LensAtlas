# Zoom lens, 6 elements, 4.7 to 22.7 mm

- lens: US8498057B2/embodiment-6
- source: US8498057B2
- example: Numerical Embodiment 6, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 22.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus".
It has 6 elements and 6 aspheric surfaces. The focal length is 4.7 to 22.7 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | not given | not given | 16.472 | 2.895 | 3.626 | 0.589897 |
| 2 | 10.3 | not given | not given | 6.028 | 10.375 | 2.506 | 0.590128 |
| 3 | 22.7 | not given | not given | 0.61 | 23.184 | 1.8 | 0.596275 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -147.609 | 0.7 | 1.72916 / 54.7 | element 1 |
| 2 | 6.732 | 1.692 | air |  |
| 3 | 12.535 | 1.93 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 37.051 | d4 | air | asphere |
| 5 | infinity | 0.65 | air | stop |
| 6 | 6.035 | 2.28 | 1.883 / 40.8 | element 3 |
| 7 | -19.954 | 0.74 | 2.00272 / 19.3 | element 4 |
| 8 | 64.149 | 0.299 | air |  |
| 9 | 7.382 | 1 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 4.015 | d10 | air | asphere |
| 11 | 146.897 | 1.83 | 1.54358 / 55.7 | element 6, asphere |
| 12 | -10.149 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.56 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.84E-04 | 2.586E-06 | 1.919E-07 | -5.208E-09 |
| 4 | 0 | -4.095E-04 | -3.67E-06 | 4.065E-07 | -1.229E-08 |
| 9 | 2.09 | -1.583E-03 | -9.607E-05 | -8.475E-07 | -2.494E-07 |
| 10 | -0.11 | 7.766E-04 | 6.135E-05 | -1.587E-05 | 1.434E-06 |
| 11 | 0 | 4.522E-04 | -3.21E-05 | 2.814E-06 | -7.709E-08 |
| 12 | 0 | 9.701E-04 | -5.396E-05 | 3.894E-06 | -9.832E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 10.3 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 22.7 | mm | 0.0908 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0114 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
