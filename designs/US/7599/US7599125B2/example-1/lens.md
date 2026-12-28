# Zoom lens, 11 elements, 5.09 to 17.47 mm, f/2.85 to 5.25

- lens: US7599125B2/example-1
- source: US7599125B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.09 to 17.47
- f_number: 2.85 to 5.25
- half_field_deg: 41.52 to 12.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus having wide angle zoom
lens system". It has 11 elements and 7 aspheric surfaces. The focal length is 5.09 to 17.47 mm at
f/2.85 to 5.25, with a half field of 41.52 to 12.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d14 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 2.85 | 41.52 | 0.6 | 8.14 | 7.45 | 2.88 | 2.44 |
| 2 | 9.59 | 3.6 | 21.15 | 5.57 | 3.17 | 5.09 | 5.26 | 2.42 |
| 3 | 17.47 | 5.25 | 12.175 | 8.25 | 0.6 | 1 | 9.03 | 2.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.844 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 9.2 | 2.4 | air |  |
| 3 | infinity | 8.2 | 1.90366 / 31.31 |  |
| 4 | infinity | 0.16 | air |  |
| 5 | 193.397 | 1.31 | 1.834 / 37.16 | element 2 |
| 6 | -49.493 | 0.15 | air |  |
| 7 | 34.261 | 2.16 | 1.6935 / 53.21 | element 3, asphere |
| 8 | -14.647 | d8 | air | asphere |
| 9 | -13.352 | 0.7 | 1.83481 / 42.71 | element 4, asphere |
| 10 | 22.682 | 0.44 | air | asphere |
| 11 | 252.82 | 1.86 | 1.92286 / 20.88 | element 5 |
| 12 | -12.842 | 0.6 | 1.883 / 40.76 | element 6 |
| 13 | -167.984 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 8.002 | 2.96 | 1.497 / 81.54 | element 7, asphere |
| 16 | -14.66 | 0.15 | air | asphere |
| 17 | 30.743 | 2.97 | 1.497 / 81.54 | element 8 |
| 18 | -10.966 | 0.15 | air |  |
| 19 | 10.806 | 2.98 | 1.497 / 81.54 | element 9 |
| 20 | -15.508 | 0.6 | 2.00069 / 25.46 | element 10 |
| 21 | 4.386 | d21 | air |  |
| 22 | 38.115 | 1.63 | 1.84666 / 23.78 | element 11 |
| 23 | -21.313 | d23 | air | asphere |
| 24 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -5.26568E-05 | -5.17282E-10 | -1.7547E-11 | 4.9469E-12 |
| 8 | 0 | -3.16635E-05 | 8.44649E-09 | 1.05767E-08 | -1.99626E-10 |
| 9 | 0 | -8.17482E-05 | 5.93052E-06 | -2.63197E-08 | 2.40547E-10 |
| 10 | 0 | -1.86445E-04 | 8.20271E-07 | 3.64313E-07 | -7.9516E-09 |
| 15 | 0 | -7.41375E-04 | 3.05688E-06 | -1.71614E-06 | 9.84684E-09 |
| 16 | 0 | 6.4364E-05 | 1.78136E-05 | -3.05757E-06 | 6.5374E-08 |
| 23 | 0 | -2.6398E-04 | 1.16721E-05 | -3.52007E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.34 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.52 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.59 | mm | 0.0384 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.33 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.47 | mm | 0.0699 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.08 | mm | 0.0163 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 3.94725), `bf_2` (calculated 3.92387), `bf_3` (calculated
  4.11827): the BF lines of Examples 1 and 2 are swapped; Example 1's spacings give the values
  printed for Example 2 (3.96, 3.94, 4.15).
