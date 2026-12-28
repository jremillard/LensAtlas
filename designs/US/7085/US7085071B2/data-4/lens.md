# Zoom lens, 8 elements, 5.002 to 14.6 mm, f/2.82 to 4.36

- lens: US7085071B2/data-4
- source: US7085071B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.002 to 14.6
- f_number: 2.82 to 4.36
- half_field_deg: 32.5 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 8 elements and 6 aspheric
surfaces. The focal length is 5.002 to 14.6 mm at f/2.82 to 4.36, with a half field of 32.5 to 11.6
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.00151 | 2.8223 | 32.5 | 1.49971 | 8.70172 | 5.99374 | 3.35911 | 1.30077 |
| 2 | 8.70017 | 3.4914 | 18.8 | 5.85028 | 4.34758 | 3.54173 | 5.92333 | 1.18795 |
| 3 | 14.5999 | 4.3598 | 11.6 | 9.30131 | 0.90015 | 1.00056 | 8.63544 | 1.01765 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.015 | 11.5002 | 1.68893 / 31.07 | element 1, asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 9.6706 | 2.8 | 1.6935 / 53.21 | element 2, asphere |
| 4 | -1256.8092 | d4 | air |  |
| 5 | -13.5835 | 0.9 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 5.029 | 0.7 | air | asphere |
| 7 | 7.9277 | 1.8 | 1.7847 / 26.29 | element 4 |
| 8 | -49.5064 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 7.7617 | 2.5 | 1.7432 / 49.34 | element 5, asphere |
| 11 | -36.1068 | 0.15 | air | asphere |
| 12 | 5.361 | 1.9996 | 1.58913 / 61.14 | element 6 |
| 13 | 100 | 0.7 | 1.84666 / 23.78 | element 7 |
| 14 | 3.4724 | d14 | air |  |
| 15 | 7.4451 | 2 | 1.618 / 63.33 | element 8 |
| 16 | 114.2284 | d16 | air |  |
| 17 | infinity | 1.05 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.3188E-04 | -2.7049E-06 | 1.5176E-08 |
| 3 | 0 | -2.7285E-04 | -3.8722E-07 | -3.3127E-09 |
| 5 | 0 | 1.9559E-04 | 1.1706E-05 | -6.1169E-07 |
| 6 | 0 | -8.5939E-04 | 1.7473E-05 | -2.9463E-06 |
| 10 | 0 | -1.0831E-04 | 2.2118E-07 | -2.0957E-06 |
| 11 | 0 | 1.3033E-04 | 4.7877E-06 | -2.8645E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.00151 | mm | 0.02 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.5 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.70017 | mm | 0.0348 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.8 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 14.5999 | mm | 0.0584 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.6 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
