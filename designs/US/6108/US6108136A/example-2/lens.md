# Zoom lens, 11 elements, 29.1 to 131.0002 mm, f/3.975 to 7.688

- lens: US6108136A/example-2
- source: US6108136A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.1 to 131.0002
- f_number: 3.975 to 7.688
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 11
elements and 4 aspheric surfaces. The focal length is 29.1 to 131.0002 mm at f/3.975 to 7.688. The
table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.1 | 3.975 | not given | 31.05 | 25.53 | 1 | 4.1071 | 38.426727 |
| 2 | 70.0001 | 6.31 | not given | 15.9894 | 8.3492 | 1.8956 | 3.7244 | 69.530318 |
| 3 | 131.0002 | 7.688 | not given | 11.7 | 1 | 3.2715 | 1.851 | 110.134761 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.2831 | 6.3 | 1.60562 / 43.7 | element 1, asphere |
| 2 | -362.7597 | 0.12 | air |  |
| 3 | -1281.9831 | 1.7 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 24.9675 | d4 | air |  |
| 5 | 30.6187 | 8.15 | 1.6668 / 33.05 | element 3 |
| 6 | -41.0492 | 1.7 | 1.7725 / 49.6 | element 4 |
| 7 | 34.6861 | d7 | air |  |
| 8 | 30.1586 | 1.5 | 1.80518 / 25.42 | element 5 |
| 9 | 14.851 | 6.5 | 1.755 / 52.32 | element 6 |
| 10 | 446.4137 | 0.15 | air |  |
| 11 | 19.8867 | 4.7 | 1.497 / 81.54 | element 7, asphere |
| 12 | -81.2541 | d12 | air |  |
| 13 | infinity | 1.1 | air | stop |
| 14 | -62.3441 | 3.5 | 1.84666 / 23.78 | element 8 |
| 15 | -14.0392 | 1.44 | 1.801 / 34.97 | element 9 |
| 16 | 25.2328 | d16 | air |  |
| 17 | 46.0269 | 1.5 | 1.741 / 52.64 | element 10 |
| 18 | 57.492 | 0.15 | air | asphere |
| 19 | 16.9664 | 1.6 | 1.48749 / 70.23 | element 11 |
| 20 | 19.9389 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.1871E-06 | -8.2676E-09 | 3.2863E-12 | -1.0949E-15 | 0 |
| 3 | 0 | -3.5604E-06 | 1.5475E-08 | -2.0127E-11 | 1.2931E-14 | 0 |
| 11 | 0 | 2.9853E-06 | 5.2472E-09 | -1.1733E-10 | 1.4765E-13 | 0 |
| 18 | 0 | 4.0187E-05 | 1.7033E-07 | -9.9266E-10 | 1.9035E-11 | -5.1569E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.4269 | mm | 0.154 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 70.0001 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.5305 | mm | 0.278 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 131.0002 | mm | 0.524 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 110.1346 | mm | 0.441 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The list of aspheric terms prints "2rd surface". It is the 3rd: the table marks surface 3 as
  aspheric, and only so the picture is sharp.
