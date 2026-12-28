# Zoom lens, 14 elements, 3.69 to 250 mm, f/3.5 to 5.88

- lens: US9946054B2/example-7
- source: US9946054B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 250
- f_number: 3.5 to 5.88
- half_field_deg: 40.73 to 0.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 3.69 to 250 mm
at f/3.5 to 5.88, with a half field of 40.73 to 0.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.69 | 3.5 | 40.73 | 0.76 | 32.26 | 18.16 | 3.79 | 3.61 | 10.39 |
| 2 | 30.39 | 4.5 | 7.27 | 47.5 | 1.95 | 9.65 | 9.61 | 10.39 | 19.45 |
| 3 | 250 | 5.88 | 0.89 | 75.59 | 2.3 | 0.45 | 13.31 | 23.56 | 7.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.397 | 1.45 | 1.91082 / 35.3 | element 1 |
| 2 | 51.66 | 5.65 | 1.497 / 81.5 | element 2 |
| 3 | -1354.043 | 0.05 | air |  |
| 4 | 50.644 | 4.36 | 1.43875 / 94.9 | element 3 |
| 5 | 240.463 | d5 | air |  |
| 6 | 214.814 | 0.75 | 1.83481 / 42.7 | element 4 |
| 7 | 8.494 | 5.44 | air |  |
| 8 | -20.911 | 0.5 | 1.88202 / 37.2 | element 5, asphere |
| 9 | 37.005 | 0.16 | air |  |
| 10 | 24.128 | 2.25 | 1.95906 / 17.5 | element 6 |
| 11 | -101.151 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.776 | 2.56 | 1.59201 / 67 | element 7, asphere |
| 14 | 92.245 | 1.38 | air | asphere |
| 15 | 19.755 | 0.5 | 1.83481 / 42.7 | element 8 |
| 16 | 11.692 | 0.23 | air |  |
| 17 | 15.143 | 0.5 | 1.883 / 40.8 | element 9 |
| 18 | 9.198 | 2.92 | 1.497 / 81.5 | element 10 |
| 19 | -16.681 | d19 | air |  |
| 20 | -316.197 | 0.5 | 1.83481 / 42.7 | element 11 |
| 21 | 10.864 | 1.34 | 1.5927 / 35.3 | element 12 |
| 22 | 26.493 | d22 | air |  |
| 23 | 22.151 | 2.98 | 1.6968 / 55.5 | element 13 |
| 24 | -16.075 | 0.5 | 2.00069 / 25.5 | element 14 |
| 25 | -29.742 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.75754E-05 | 2.72897E-07 | -1.65454E-09 |
| 13 | 0.460947 | -9.93967E-05 | -1.75955E-06 | -1.07588E-08 |
| 14 | 0 | 7.67867E-05 | -1.79385E-06 | 4.70185E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.39 | mm | 0.0416 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.73 deg, position 1 | 3.18 | mm | 0.0636 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 30.39 | mm | 0.122 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.45 | mm | 0.0778 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.27 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 250 | mm | 1 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.69 | mm | 0.125 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.89 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.66789): the printed height is that without distortion.
