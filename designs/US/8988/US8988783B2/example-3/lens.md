# Zoom lens, 13 elements, 12.25 to 39.12 mm, f/2.88

- lens: US8988783B2/example-3
- source: US8988783B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.25 to 39.12
- f_number: 2.88
- half_field_deg: 44.55 to 15.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 13 elements and 6 aspheric surfaces. The focal length is 12.25 to 39.12 mm at
f/2.88, with a half field of 44.55 to 15.22 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 12.25 | 2.88 | 44.555 | 0.8001 | 18.8282 | 1.8543 | 3.4178 |
| 2 | 21.89 | 2.88 | 26.85 | 4.8157 | 6.5905 | 7.6449 | 8.7826 |
| 3 | 39.12 | 2.88 | 15.225 | 26.9627 | 1.0728 | 12.9554 | 10.8036 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.8336 | 2.4 | 1.80518 / 25.42 | element 1 |
| 2 | 39.6462 | 7.714 | 1.618 / 63.33 | element 2 |
| 3 | 219.9591 | d3 | air |  |
| 4 | 122.4799 | 1.5 | 1.7432 / 49.29 | element 3, asphere |
| 5 | 12.4496 | 6.938 | air | asphere |
| 6 | -24.3734 | 1.2 | 1.497 / 81.54 | element 4 |
| 7 | 19.5116 | 4.355 | 1.7552 / 27.51 | element 5 |
| 8 | -69.6015 | 1.882 | air |  |
| 9 | -16.7022 | 1.1 | 1.7725 / 49.6 | element 6 |
| 10 | -32.0865 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 29.9777 | 5.816 | 1.58313 / 59.38 | element 7, asphere |
| 13 | -67.2459 | 3.114 | air | asphere |
| 14 | 130.6893 | 4.356 | 1.497 / 81.54 | element 8 |
| 15 | -23.9362 | 0.063 | air |  |
| 16 | 51.3215 | 1.2 | 1.80518 / 25.42 | element 9 |
| 17 | 16.5023 | 7.777 | 1.497 / 81.54 | element 10 |
| 18 | -29.9311 | d18 | air | asphere |
| 19 | 190.4001 | 0.92 | 1.8061 / 40.88 | element 11, asphere |
| 20 | 13.1575 | 1.671 | 2.00272 / 19.32 | element 12 |
| 21 | 17.0245 | d21 | air |  |
| 22 | 41.9268 | 10.493 | 1.48749 / 70.23 | element 13 |
| 23 | -28.1005 | 11.898 | air |  |
| 24 | infinity | 4 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.0694 | 1.5465E-05 | 9.0982E-08 | -5.9141E-10 | 1.5216E-12 |
| 5 | 0.1785 | -1.9529E-05 | -5.1527E-08 | 1.4863E-09 | -1.8662E-11 |
| 12 | -2.8742 | -2.9944E-06 | -9.5769E-09 | -9.2746E-10 | 1.229E-13 |
| 13 | 9.0052 | 4.2067E-05 | 5.929E-09 | -1.0964E-09 | 1.3267E-12 |
| 18 | -0.67 | -2.138E-06 | 1.6908E-08 | 9.5909E-11 | -9.5791E-13 |
| 19 | 9.0261 | -5.2267E-06 | -6.1396E-08 | 3.4378E-09 | -3.4511E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.25 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.555 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 21.89 | mm | 0.0876 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.85 deg, position 2 | 10.82 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 39.12 | mm | 0.156 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.225 deg, position 3 | 10.82 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
