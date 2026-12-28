# Zoom lens, 6 elements, 5.207 to 19.296 mm, f/3.18 to 6.8

- lens: US8885265B2/embodiment-8
- source: US8885265B2
- example: Embodiment 8, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.207 to 19.296
- f_number: 3.18 to 6.8
- half_field_deg: 37.34 to 11.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 5.207 to 19.296 mm at f/3.18 to 6.8,
with a half field of 37.34 to 11.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2066 | 3.17572 | 37.3449 | 11.7411 | 3.7176 | 3.1878 | 0.421949 |
| 2 | 10.0505 | 4.48077 | 21.5506 | 4.6022 | 8.795 | 2.5819 | 0.402021 |
| 3 | 19.2959 | 6.79518 | 11.5293 | 0.5 | 16.7944 | 3.011 | 0.383503 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.4066 | 0.1 | 1.72916 / 54.7 | element 1 |
| 2 | 5.0772 | 1.3898 | air |  |
| 3 | 7.9114 | 1.5128 | 1.6069 / 27 | element 2, asphere |
| 4 | 19.4565 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 4.2019 | 1.6906 | 1.72916 / 54.7 | element 3 |
| 7 | -6.2509 | 0.4 | 1.62004 / 36.3 | element 4 |
| 8 | 15.7302 | 0.4516 | air |  |
| 9 | 7.2946 | 0.8009 | 1.6069 / 27 | element 5, asphere |
| 10 | 3.6597 | d10 | air |  |
| 11 | 84.4996 | 1.5476 | 1.52996 / 55.8 | element 6, asphere |
| 12 | -12.0426 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.17112E-04 | 2.37957E-05 | -1.22796E-05 | 2.21716E-06 | -2.05357E-07 | 9.41647E-09 | -1.65687E-10 |
| 4 | 0 | -5.27621E-04 | -2.25926E-05 | 1.36457E-06 | -1.80739E-07 | 7.12765E-09 | 0 | 0 |
| 9 | 0 | -4.8288E-03 | 9.2157E-05 | -2.11066E-04 | 3.04428E-05 | -2.65326E-07 | 0 | 0 |
| 11 | 0 | 4.38921E-04 | -5.78879E-05 | 7.93736E-06 | -3.54399E-07 | 5.96978E-09 | 0 | 0 |
| 12 | 0 | 9.02012E-04 | -1.28252E-04 | 1.38821E-05 | -5.94293E-07 | 9.68741E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2066 | mm | 0.0208 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.42194 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.3449 deg, position 1 | 3.485 | mm | 0.0697 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 10.0505 | mm | 0.0402 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.40201 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 19.2959 | mm | 0.0772 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.38349 | mm | 0.00965 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
