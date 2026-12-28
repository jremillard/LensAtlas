# Zoom lens, 7 elements, 5.389 to 25.287 mm, f/2.91 to 6.16

- lens: US8004772B2/table-41
- source: US8004772B2
- example: Table 41, TABLE-US-00041 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.389 to 25.287
- f_number: 2.91 to 6.16
- half_field_deg: 37.64 to 8.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 5.389 to 25.287 mm at f/2.91 to 6.16,
with a half field of 37.64 to 8.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.3887 | 2.90678 | 37.644 | 14.8608 | 2.636 | 3.839 | 0.419595 |
| 2 | 11.4765 | 4.47443 | 18.1179 | 4.6809 | 8.2604 | 4.0496 | 0.344691 |
| 3 | 25.2865 | 6.16111 | 8.4394 | 0.2 | 21.7344 | 2.6861 | 0.393088 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.47399 | 1.06 | 1.8528 / 39 | element 1 |
| 2 | 6.01722 | 1.504 | air | asphere |
| 3 | 8.59181 | 1.75 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 14.381 | d4 | air |  |
| 5 | 6.08005 | 1.5677 | 1.68863 / 52.8 | element 3, asphere |
| 6 | -35.80408 | 0.1 | air |  |
| 7 | 7.98466 | 1.4863 | 1.83481 / 42.7 | element 4 |
| 8 | -7.5771 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -7.5771 | 0.4 | 1.71736 / 29.5 | element 6 |
| 10 | 3.50287 | 0.985 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -122.3927 | 1.334 | 1.68863 / 52.8 | element 7, asphere |
| 13 | -12.51244 | d13 | air | asphere |
| 14 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.40153 | 8.22636E-04 | 7.20741E-06 | -3.32095E-06 | 2.82431E-07 | -9.82219E-09 | 1.18759E-10 |
| 3 | 0 | 1.68228E-04 | 3.35892E-06 | -2.18948E-06 | 1.71047E-07 | -5.51145E-09 | 6.181E-11 |
| 5 | 0 | -8.68691E-04 | -1.04599E-05 | -4.13399E-07 | -1.71635E-07 | 3.28061E-08 | -1.59341E-09 |
| 12 | 0 | 7.33143E-05 | 8.19768E-07 | -1.14709E-06 | 1.69694E-07 | -4.3425E-09 | 0 |
| 13 | 0 | 3.98865E-04 | -2.32267E-05 | 1.39281E-06 | 2.04809E-08 | -9.18152E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3887 | mm | 0.0216 | printed | TABLE-US-00041 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.41957 | mm | 0.006 | printed | TABLE-US-00041 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.644 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00041 or the text next to it |
| f_2 | focal length | position 2 | 11.4765 | mm | 0.0459 | printed | TABLE-US-00041 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.34467 | mm | 0.006 | printed | TABLE-US-00041 or the text next to it |
| f_3 | focal length | position 3 | 25.2865 | mm | 0.101 | printed | TABLE-US-00041 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.39309 | mm | 0.0126 | printed | TABLE-US-00041 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
