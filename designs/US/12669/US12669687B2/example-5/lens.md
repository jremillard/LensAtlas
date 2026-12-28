# Zoom lens, 15 elements, 28.8 to 67.9 mm, f/2.88

- lens: US12669687B2/example-5
- source: US12669687B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 67.9
- f_number: 2.88
- half_field_deg: 34.93 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 15 elements and 4 aspheric surfaces. The focal length is 28.8 to 67.9 mm at f/2.88,
with a half field of 34.93 to 17.67 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d23 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.88 | 34.93 | 0.85 | 23.29 | 1.76 | 14.14 | 13 |
| 2 | 50 | 2.88 | 23.4 | 16.48 | 7.35 | 2.21 | 13.73 | 23.33 |
| 3 | 67.9 | 2.88 | 17.67 | 27.47 | 2.9 | 1 | 15.15 | 30.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.085 | 7.3 | 1.497 / 81.7 | element 1 |
| 2 | -1574.782 | d2 | air |  |
| 3 | 60.612 | 1.6 | 1.8919 / 37.1 | element 2 |
| 4 | 21.042 | 9.52 | air |  |
| 5 | -77.202 | 1.25 | 1.60311 / 60.6 | element 3 |
| 6 | 23.779 | 5.97 | 1.90366 / 31.3 | element 4 |
| 7 | -399.826 | 3.48 | air |  |
| 8 | -33.442 | 1 | 1.8515 / 40.8 | element 5 |
| 9 | -68.541 | d9 | air |  |
| 10 | infinity | 0.6 | air | stop |
| 11 | 40.797 | 3.56 | 2.001 / 29.1 | element 6 |
| 12 | 3588.308 | 3.82 | air |  |
| 13 | 88.425 | 3.79 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -75.107 | 2.3 | air | asphere |
| 15 | -42.118 | 1.2 | 1.77047 / 29.7 | element 8 |
| 16 | 122.233 | 2.24 | air |  |
| 17 | infinity | 1.2 | 1.85478 / 24.8 | element 9 |
| 18 | 25.603 | 6.52 | 1.497 / 81.7 | element 10 |
| 19 | -54.236 | 1 | air |  |
| 20 | 50.362 | 4.17 | 1.58313 / 59.4 | element 11, asphere |
| 21 | -173.006 | 0.2 | air | asphere |
| 22 | 73.842 | 7.91 | 1.59522 / 67.7 | element 12 |
| 23 | -30.992 | d23 | air |  |
| 24 | 73.148 | 1.1 | 1.6134 / 44.3 | element 13 |
| 25 | 23.688 | d25 | air |  |
| 26 | -46.222 | 1.3 | 1.744 / 44.8 | element 14 |
| 27 | 38.043 | 5.96 | 1.92286 / 20.9 | element 15 |
| 28 | -264.067 | d28 | air |  |
| 29 | infinity | 2 | 1.544 / 66.3 |  |
| 30 | infinity | 1.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -9.51958E-06 | 3.27515E-08 | -6.64755E-10 | 3.31255E-12 | -7.78473E-15 |
| 14 | 0 | -6.21422E-06 | 2.98009E-08 | -6.6284E-10 | 3.56637E-12 | -8.29869E-15 |
| 20 | 0 | -4.06926E-06 | -4.50722E-08 | 1.02428E-10 | -1.37819E-12 | 1.60037E-15 |
| 21 | 0 | 1.13553E-05 | -3.1866E-08 | 4.63977E-11 | -1.17301E-12 | 1.72462E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.93 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.39 | mm | 0.0616 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 25.72 | mm | 0.103 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 33.01 | mm | 0.132 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: back focus.
- **Doubtful value** `ih_1` (calculated 18.758): printed image height 21.64 is the nominal
  (distortion-corrected) sensor half diagonal; the printed half angle gives about 18.8 mm real
  chief-ray height at wide.
