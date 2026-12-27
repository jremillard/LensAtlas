# Camera lens, 12 elements, 12.227 mm, f/3.62

- lens: US10012822B2/example-1
- source: US10012822B2
- example: Practical Example 1, TABLE-US-00002 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.227
- f_number: 3.62
- half_field_deg: 41.68
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens device and camera system with zoom lens system, and imaging apparatus
with zoom lens system". It has 12 elements and 5 aspheric surfaces. The focal length is 12.227 mm at
f/3.62, with a half field of 41.68 degrees.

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
- Half field: 41.6844 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.9716 | 1.25 | 1.8061 / 33.3 | element 1 |
| 2 | 26.9574 | 8.3922 | 1.5168 / 64.2 | element 2 |
| 3 | 290.2979 | 0.5 | air |  |
| 4 | 66.334 | 1.1 | 1.90366 / 31.3 | element 3 |
| 5 | 11.9766 | 5.1398 | air |  |
| 6 | -74.9292 | 0.8 | 1.72916 / 54.7 | element 4 |
| 7 | 23.7598 | 2.2188 | air |  |
| 8 | 23.107 | 2.2104 | 1.94595 / 18 | element 5 |
| 9 | 86.8852 | 25.4195 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 24.2091 | 1.5639 | 1.58699 / 59.5 | element 6, asphere |
| 12 | -108.2962 | 5.968 | air |  |
| 13 | 22.0463 | 2.0594 | 1.5338 / 55.6 | element 7, asphere |
| 14 | -47.0437 | 1 | air | asphere |
| 15 | 1783.1386 | 0.6 | 1.8061 / 33.3 | element 8 |
| 16 | 9.6377 | 3.5605 | 1.59282 / 68.6 | element 9 |
| 17 | -18.963 | 3.4558 | air |  |
| 18 | -184.7927 | 0.6 | 1.59282 / 68.6 | element 10 |
| 19 | 14.4229 | 5.6361 | air |  |
| 20 | -29.3718 | 1.5 | 1.5338 / 55.6 | element 11, asphere |
| 21 | -26.2789 | 0.25 | air | asphere |
| 22 | 274.9844 | 2.2653 | 1.5811 / 61.8 | element 12 |
| 23 | -59.2763 | 13.246451 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -2.79478E-05 | -7.73874E-07 | 3.47864E-08 | -8.32552E-10 | 7.96233E-12 |
| 13 | 0 | -3.73188E-05 | 2.62144E-06 | -1.76305E-07 | 4.59616E-09 | -8.03868E-11 |
| 14 | 0 | 2.20394E-05 | 7.52495E-07 | -7.07784E-08 | 9.81716E-10 | -3.392E-11 |
| 20 | 0 | -4.40472E-05 | 7.16309E-07 | -5.51273E-09 | 0 | 0 |
| 21 | 0 | -4.42085E-05 | 5.26469E-07 | -3.83691E-09 | -3.92159E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.2271 | mm | 0.0489 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.08698 | mm | 0.0563 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.6844 deg | 10 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 13.2465). The patent means something else, or the number was misread.
