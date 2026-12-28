# Zoom lens, 15 elements, 28.8 to 67.9 mm, f/2.88 to 2.92

- lens: US12669687B2/example-1
- source: US12669687B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 67.9
- f_number: 2.88 to 2.92
- half_field_deg: 34.93 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 15 elements and 4 aspheric surfaces. The focal length is 28.8 to 67.9 mm at f/2.88 to
2.92, with a half field of 34.93 to 17.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d16 | d19 | d23 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.88 | 34.93 | 0.85 | 21.64 | 4.86 | 2 | 3.22 | 12.68 | 13 |
| 2 | 49 | 2.88 | 23.82 | 15.7 | 7.73 | 2.83 | 4.04 | 3.12 | 12.78 | 23.93 |
| 3 | 67.9 | 2.92 | 17.67 | 26.56 | 2.9 | 2.01 | 4.86 | 2 | 13.9 | 32.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.698 | 7.4 | 1.497 / 81.7 | element 1 |
| 2 | -1074.771 | d2 | air |  |
| 3 | 95.769 | 1.6 | 1.8919 / 37.1 | element 2 |
| 4 | 22.455 | 7.05 | air |  |
| 5 | -369.959 | 1.25 | 1.60311 / 60.6 | element 3 |
| 6 | 22.126 | 7 | 1.90366 / 31.3 | element 4 |
| 7 | 412.508 | 4.86 | air |  |
| 8 | -36.457 | 1 | 1.8515 / 40.8 | element 5 |
| 9 | -89.252 | d9 | air |  |
| 10 | infinity | 0.65 | air | stop |
| 11 | 43.928 | 3.45 | 2.001 / 29.1 | element 6 |
| 12 | -750 | 2.4 | air |  |
| 13 | 106.432 | 3.7 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -70.798 | 2.33 | air | asphere |
| 15 | -41.445 | 1.2 | 1.77047 / 29.7 | element 8 |
| 16 | 220.269 | d16 | air |  |
| 17 | infinity | 1.2 | 1.85478 / 24.8 | element 9 |
| 18 | 28.842 | 6.1 | 1.497 / 81.7 | element 10 |
| 19 | -56.203 | d19 | air |  |
| 20 | 55.622 | 3.8 | 1.58313 / 59.4 | element 11, asphere |
| 21 | -248.88 | 0.2 | air | asphere |
| 22 | 69.909 | 7.75 | 1.59522 / 67.7 | element 12 |
| 23 | -31.69 | d23 | air |  |
| 24 | 71.379 | 1.1 | 1.6134 / 44.3 | element 13 |
| 25 | 23.38 | d25 | air |  |
| 26 | -53.964 | 1.3 | 1.744 / 44.8 | element 14 |
| 27 | 43.097 | 4.8 | 1.92286 / 20.9 | element 15 |
| 28 | -750 | d28 | air |  |
| 29 | infinity | 2 | 1.544 / 66.3 |  |
| 30 | infinity | 1.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -5.91734E-06 | -1.25922E-08 | -6.96192E-11 | -1.24634E-13 | 3.32938E-16 |
| 14 | 0 | -2.81431E-06 | -1.15888E-08 | -1.2081E-10 | 3.67743E-13 | -6.62375E-16 |
| 20 | 0 | -2.16306E-06 | -3.51669E-08 | 3.80997E-12 | -8.02806E-13 | 7.68937E-16 |
| 21 | 0 | 1.35282E-05 | -2.86368E-08 | 3.89958E-11 | -1.08816E-12 | 1.8361E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.39 | mm | 0.0616 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.93 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 49 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 26.31 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 34.87 | mm | 0.139 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 18.7713): printed image height 21.64 is the nominal
  (distortion-corrected) sensor half diagonal; the printed half angle gives about 18.8 mm real
  chief-ray height at wide.
