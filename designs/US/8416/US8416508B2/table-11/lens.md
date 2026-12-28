# Zoom lens, 6 elements, 2.87 to 8.55 mm, f/3.5 to 6.1

- lens: US8416508B2/table-11
- source: US8416508B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.87 to 8.55
- f_number: 3.5 to 6.1
- half_field_deg: 48 to 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Imaging device". It has 6 elements and 9 aspheric
surfaces. The focal length is 2.87 to 8.55 mm at f/3.5 to 6.1, with a half field of 48 to 16.8
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 2.87 | 3.5 | 48 | 7.219 | 0.84 | 2.195 | 0.001746 |
| 2 | 5.1 | 4.9 | 27.7 | 3.408 | 4.843 | 2.005 | 0.002588 |
| 3 | 8.55 | 6.1 | 16.8 | 0.13 | 2.125 | 8 | 0.009441 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.58913 / 61.2 | element 1 |
| 2 | 4.323 | 1.113 | air | asphere |
| 3 | infinity | 4.871 | 1.744 / 44.9 |  |
| 4 | infinity | 0.192 | air |  |
| 5 | -56.67 | 0.5 | 1.54358 / 55.7 | element 2, asphere |
| 6 | 4.381 | 0.125 | air |  |
| 7 | 4.534 | 1.178 | 1.60641 / 27.2 | element 3 |
| 8 | 17.866 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 3.31 | 2.241 | 1.497 / 81.6 | element 4, asphere |
| 11 | -4.727 | 0.428 | air | asphere |
| 12 | 21.963 | 0.629 | 1.60641 / 27.2 | element 5, asphere |
| 13 | 3.585 | d13 | air | asphere |
| 14 | infinity | 1.045 | 1.54358 / 55.7 | element 6, asphere |
| 15 | -10.679 | d15 | air | asphere |
| 16 | infinity | 4.423 | 1.744 / 44.9 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.445 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.718E-03 | -1.39E-05 | -5.571E-06 |
| 5 | 0 | -5.773E-03 | 1.733E-04 | 0 |
| 8 | 0 | -3.416E-03 | 2.289E-04 | 0 |
| 10 | 0 | -3.141E-03 | -2.935E-04 | -2.615E-04 |
| 11 | 0 | 7.032E-03 | -4.106E-03 | 2.001E-04 |
| 12 | 0 | 6.2E-04 | -5.829E-03 | 3.015E-04 |
| 13 | 0 | 4.55E-04 | -2.585E-03 | 3.486E-04 |
| 14 | 0 | -5.996E-04 | -1.856E-04 | -3.835E-05 |
| 15 | 0 | -6.259E-04 | -1.493E-04 | -3.316E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.87 | mm | 0.0115 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.0 deg, position 1 | 2.57 | mm | 0.0514 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 5.1 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.7 deg, position 2 | 2.57 | mm | 0.0514 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 8.55 | mm | 0.0342 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.8 deg, position 3 | 2.57 | mm | 0.0514 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, Abbe numbers.
- **Doubtful value** `ih_1` (calculated 2.50664): the printed height may be that of the image
  sensor, or a rounded field angle.
