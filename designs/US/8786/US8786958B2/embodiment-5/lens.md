# Zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8786958B2/embodiment-5
- source: US8786958B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 40.36 to 14.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 8 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 40.36 to 14.88 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4901 | 3.64067 | 40.3603 | 21.4201 | 2.0147 | 5.7042 | 14.198511 |
| 2 | 24.234 | 5.61713 | 24.4537 | 8.256 | 6.2365 | 6.6412 | 14.197946 |
| 3 | 40.53 | 5.82427 | 14.8778 | 0.6 | 12.6188 | 9.1835 | 14.196707 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.0981 | 0.8 | 1.91082 / 35.2 | element 1 |
| 2 | 9.8272 | 5.7618 | air |  |
| 3 | -23.4974 | 0.45 | 1.587 / 59.6 | element 2, asphere |
| 4 | -1000 | 0.2 | air | asphere |
| 5 | 29.7113 | 1.4513 | 1.94595 / 18 | element 3 |
| 6 | 85.2862 | d6 | air |  |
| 7 | 12.4255 | 2.0568 | 1.772 / 50 | element 4, asphere |
| 8 | -235.6479 | 1 | air | asphere |
| 9 | infinity | 2.2285 | air | stop |
| 10 | 38.9274 | 1.2812 | 1.8061 / 33.3 | element 5 |
| 11 | 6.9431 | 2.5691 | 1.497 / 81.6 | element 6 |
| 12 | -30.5564 | 1.5 | air |  |
| 13 | 48.3262 | 1.2456 | 1.53172 / 48.8 | element 7 |
| 14 | -147.4925 | d14 | air |  |
| 15 | -92.5169 | 0.3 | 1.81 / 41 | element 8, asphere |
| 16 | 14.2117 | d16 | air | asphere |
| 17 | 32.8859 | 3.3866 | 1.81 / 41 | element 9, asphere |
| 18 | -82.4354 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.33157E-05 | -2.79073E-06 | 3.72462E-08 | -3.06047E-10 | 0 | 0 |
| 4 | 0 | 3.22844E-05 | -2.74529E-06 | 3.20863E-08 | -2.45826E-10 | 0 | 0 |
| 7 | 0 | -3.59794E-05 | 1.1575E-06 | -5.04598E-08 | 6.27816E-10 | 0 | 0 |
| 8 | 0 | 3.61308E-05 | 8.56856E-07 | -4.4502E-08 | 5.94417E-10 | 0 | 0 |
| 15 | 0 | 1E-04 | -7.2819E-06 | 1.4861E-07 | 6.18095E-10 | 0 | 0 |
| 16 | 0 | 1.01967E-04 | -6.31513E-06 | 8.61795E-08 | 1.00261E-09 | 0 | 0 |
| 17 | 0 | -5.84835E-05 | 1.04307E-06 | -1.21759E-08 | 1.33404E-10 | -1.39644E-12 | 4.67445E-15 |
| 18 | 0 | -6.36928E-05 | 5.52209E-07 | -2.997E-09 | 6.75449E-11 | -1.1853E-12 | 4.26784E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4901 | mm | 0.058 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.3603 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 24.234 | mm | 0.0969 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.4537 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 40.53 | mm | 0.162 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.8778 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
