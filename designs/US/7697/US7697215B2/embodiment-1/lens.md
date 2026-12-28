# Zoom lens, 7 elements, 5.95 to 17.34 mm, f/2.87 to 5.17

- lens: US7697215B2/embodiment-1
- source: US7697215B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 17.34
- f_number: 2.87 to 5.17
- half_field_deg: 31.7 to 11.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 3 aspheric surfaces. The focal length is 5.95 to 17.34 mm at f/2.87 to 5.17,
with a half field of 31.7 to 11.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.95 | 2.87 | 31.695 | 14.046 | 4.484 | 4.089 | 0.897074 |
| 2 | 10.05 | 3.77 | 19.775 | 6.681 | 10.535 | 2.746 | 0.886482 |
| 3 | 17.34 | 5.17 | 11.63 | 1.372 | 18.188 | 2.061 | 0.864812 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.37 | 1.3 | 1.8047 / 40.97 | element 1 |
| 2 | 5.089 | 1.7 | air | asphere |
| 3 | 8.63 | 1.4 | 1.84666 / 23.78 | element 2 |
| 4 | 21.558 | d4 | air |  |
| 5 | infinity | 0.9 | air | stop |
| 6 | 4.905 | 1.35 | 1.80431 / 40.87 | element 3, asphere |
| 7 | 37.49 | 0.3 | air |  |
| 8 | 17.166 | 0.9 | 1.6968 / 55.48 | element 4 |
| 9 | -258.388 | 0.4 | 1.80518 / 25.46 | element 5 |
| 10 | 4.024 | 0.491 | air |  |
| 11 | 18.693 | 1.2 | 1.72916 / 54.66 | element 6 |
| 12 | -21.749 | d12 | air |  |
| 13 | 14.894 | 1.5 | 1.60602 / 57.44 | element 7, asphere |
| 14 | -92.171 | d14 | air |  |
| 15 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.323771 | -2.71367E-04 | -7.36449E-06 | 6.64887E-08 | -1.04739E-08 |
| 6 | -0.429404 | 6.0713E-06 | -9.25169E-06 | 1.68485E-06 | -8.85496E-08 |
| 13 | 0 | -2.08234E-04 | 2.88562E-05 | -1.8668E-06 | 4.45764E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.34 | mm | 0.0694 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
