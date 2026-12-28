# Zoom lens, 16 elements, 18.6 to 193.27 mm, f/3.48 to 5.88

- lens: US9207438B2/example-1
- source: US9207438B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 193.27
- f_number: 3.48 to 5.88
- half_field_deg: 36.27 to 4.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pick-up apparatus having
the same". It has 16 elements and 4 aspheric surfaces. The focal length is 18.6 to 193.27 mm at
f/3.48 to 5.88, with a half field of 36.27 to 4.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.48 | 36.27 | 1.18 | 4.8 | 28.6 | 11.77 | 38.09 |
| 2 | 60.4 | 4.98 | 12.74 | 30.51 | 5.63 | 12.17 | 4.09 | 63.96 |
| 3 | 193.27 | 5.88 | 4.04 | 56.25 | 11.04 | 2.46 | 1.47 | 77.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.227 | 2 | 1.90366 / 31.3 | element 1 |
| 2 | 61.298 | 8.47 | 1.497 / 81.5 | element 2 |
| 3 | -579.136 | 0.1 | air |  |
| 4 | 60.082 | 6.39 | 1.603 / 65.4 | element 3 |
| 5 | 411.197 | d5 | air |  |
| 6 | 2255.189 | 1.55 | 1.816 / 46.6 | element 4, asphere |
| 7 | 17.837 | 6.6 | air |  |
| 8 | -76.484 | 1.2 | 1.816 / 46.6 | element 5 |
| 9 | 58.5 | 0.1 | air |  |
| 10 | 31.253 | 5.66 | 1.84666 / 23.9 | element 6 |
| 11 | -56.963 | d11 | air |  |
| 12 | -25.067 | 1 | 1.72916 / 54.7 | element 7 |
| 13 | 269.26 | d13 | air | asphere |
| 14 | infinity | 0.38 | air | stop |
| 15 | 55.473 | 2.57 | 1.6516 / 58.5 | element 8 |
| 16 | -44.336 | 0.1 | air |  |
| 17 | 33.951 | 3.64 | 1.48749 / 70.2 | element 9 |
| 18 | -27.965 | 0.8 | 1.84666 / 23.9 | element 10 |
| 19 | -128.204 | 1.42 | air |  |
| 20 | -60.556 | 1 | 1.67003 / 47.2 | element 11, asphere |
| 21 | 21.942 | 1.89 | 1.84666 / 23.9 | element 12 |
| 22 | 48.455 | d22 | air |  |
| 23 | 27.549 | 3.1 | 1.48749 / 70.2 | element 13 |
| 24 | 149.861 | 0.15 | air |  |
| 25 | 31.779 | 5.33 | 1.497 / 81.5 | element 14 |
| 26 | -36.741 | 0.15 | air |  |
| 27 | -715.087 | 1.09 | 1.854 / 40.4 | element 15, asphere |
| 28 | 24.341 | 2.1 | air |  |
| 29 | 83.257 | 3.36 | 1.83481 / 42.7 | element 16 |
| 30 | -192.687 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.35897E-06 | -4.91712E-09 | 1.41283E-12 | 5.95554E-17 |
| 13 | 0 | -1.20124E-06 | 1.03446E-08 | -5.05143E-11 | -1.11959E-12 |
| 20 | 0 | 2.73999E-06 | 6.72334E-09 | 7.09581E-11 | -1.27996E-12 |
| 27 | 0 | -2.00157E-05 | -2.42943E-08 | 1.01958E-10 | -3.98635E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.09 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.27 deg, position 1 | 13.65 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 60.4 | mm | 0.242 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.96 | mm | 0.256 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.74 deg, position 2 | 13.65 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 193.27 | mm | 0.773 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.06 | mm | 0.308 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.04 deg, position 3 | 13.65 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 12.9359), `ih_2` (calculated 14.1307), `ih_3` (calculated
  13.9888): the printed height is that without distortion.
