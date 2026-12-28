# Zoom lens, 8 elements, 3.362 to 15.677 mm, f/3.22 to 7.18

- lens: US9274326B2/embodiment-8
- source: US9274326B2
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.362 to 15.677
- f_number: 3.22 to 7.18
- half_field_deg: 64.22 to 14.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 8 elements and 10 aspheric surfaces. The focal length is
3.362 to 15.677 mm at f/3.22 to 7.18, with a half field of 64.22 to 14.58 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 3.3625 | 3.22437 | 64.2153 | 12.7263 | 2.8234 | 2.283 | 0.498999 |
| 2 | 7.2572 | 4.49045 | 29.7286 | 4.4252 | 3.1652 | 5.2245 | 0.529729 |
| 3 | 15.677 | 7.18257 | 14.5799 | 0.5 | 4.251 | 11.0231 | 0.472135 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.2032 | 0.3 | 1.883 / 40.8 | element 1 |
| 2 | 6.0907 | 3.764 | air |  |
| 3 | 18.3096 | 0.3 | 1.8047 / 41 | element 2, asphere |
| 4 | 5.9926 | 0.6227 | air | asphere |
| 5 | 7.0291 | 1.3132 | 2.102 / 16.8 | element 3, asphere |
| 6 | 9.9976 | d6 | air | asphere |
| 7 | infinity | -0.2 | air | stop |
| 8 | 3.3583 | 1.8775 | 1.59282 / 68.6 | element 4 |
| 9 | -55.7037 | 0.4 | 2.00272 / 19.3 | element 5 |
| 10 | 16.7317 | 0.547 | air |  |
| 11 | 13.4311 | 0.6 | 1.52996 / 55.8 | element 6, asphere |
| 12 | -109.9386 | d12 | air | asphere |
| 13 | -11.8751 | 0.6 | 1.52996 / 55.8 | element 7, asphere |
| 14 | -36.8637 | d14 | air | asphere |
| 15 | -19.1167 | 0.6366 | 1.52996 / 55.8 | element 8, asphere |
| 16 | -311.25 | 0.31 | air | asphere |
| 17 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.48117E-03 | 3.25755E-04 | -1.13041E-05 | 1.79883E-07 | -1.00756E-09 | 0 | 0 |
| 4 | 0 | -4.28795E-03 | 2.92617E-04 | -7.2178E-06 | 3.54352E-08 | 0 | 0 | 0 |
| 5 | 0 | -2.11899E-04 | 3.38194E-05 | -4.93255E-06 | 3.78156E-07 | -2.32827E-08 | 8.83376E-10 | -1.47055E-11 |
| 6 | 0 | -5.8113E-04 | 8.55558E-05 | -9.17056E-06 | 3.97899E-07 | -7.09442E-09 | 0 | 0 |
| 11 | 0 | -5.48904E-03 | 7.59798E-04 | 1.7973E-04 | -1.15141E-05 | 9.47513E-07 | 0 | 0 |
| 12 | 0 | 1.65468E-03 | 1.7131E-03 | 1.4888E-04 | 4.57085E-05 | 0 | 0 | 0 |
| 13 | 0 | -6.63388E-03 | 2.5292E-03 | -4.80569E-05 | -7.76933E-06 | -1.20178E-19 | 0 | 0 |
| 14 | 0 | -5.46239E-03 | 2.09281E-03 | -6.75217E-05 | 4.08703E-08 | -6.14282E-19 | 0 | 0 |
| 15 | 0 | -7.25468E-03 | 9.4119E-04 | -3.92942E-05 | 5.49659E-07 | 0 | 0 | 0 |
| 16 | 0 | -8.46392E-03 | 9.62834E-04 | -3.97087E-05 | 4.93654E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3625 | mm | 0.0135 | printed | TABLE-US-00022 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49888 | mm | 0.006 | printed | TABLE-US-00022 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 64.2153 deg, position 1 | 3.52 | mm | 0.0704 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 7.2572 | mm | 0.029 | printed | TABLE-US-00022 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52951 | mm | 0.006 | printed | TABLE-US-00022 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.7286 deg, position 2 | 3.8 | mm | 0.076 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 15.677 | mm | 0.0627 | printed | TABLE-US-00022 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.47158 | mm | 0.00784 | printed | TABLE-US-00022 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.5799 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
