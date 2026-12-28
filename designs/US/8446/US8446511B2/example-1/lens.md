# Zoom lens, 12 elements, 14.281 to 40.651 mm, f/3.48 to 5.76

- lens: US8446511B2/example-1
- source: US8446511B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.281 to 40.651
- f_number: 3.48 to 5.76
- half_field_deg: 40.85 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 12 elements and 4 aspheric surfaces. The focal length
is 14.281 to 40.651 mm at f/3.48 to 5.76, with a half field of 40.85 to 14.7 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.28058 | 3.4824 | 40.85 | 0.99972 | 25.10689 | 10.33688 | 1.19364 | 13.5075 |
| 2 | 24.22973 | 3.8174 | 24.2 | 12.80797 | 6.78556 | 11.54172 | 1.1879 | 18.80782 |
| 3 | 40.65127 | 5.7579 | 14.7 | 16.15066 | 3.41673 | 1.50036 | 1.18619 | 28.88126 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.971 | 1.5 | 1.92286 / 18.9 | element 1 |
| 2 | 49.4676 | 3.7352 | 1.804 / 46.57 | element 2 |
| 3 | 143.9824 | d3 | air |  |
| 4 | 90.1274 | 1.5053 | 1.84666 / 23.78 | element 3 |
| 5 | 13.8963 | 7.4674 | air |  |
| 6 | -40.0282 | 1.1523 | 1.6935 / 53.2 | element 4, asphere |
| 7 | 26.4226 | 0.4177 | air |  |
| 8 | 24.4014 | 4.8612 | 1.84666 / 23.78 | element 5 |
| 9 | -79.3088 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 18.0936 | 2.7323 | 1.8208 / 42.71 | element 6, asphere |
| 12 | 165.5978 | 4.2202 | air | asphere |
| 13 | 22.9053 | 1.3929 | 1.84666 / 23.78 | element 7 |
| 14 | 10.6875 | 4.1457 | 1.497 / 81.54 | element 8 |
| 15 | -83.1506 | 0.1 | air | asphere |
| 16 | 92.4799 | 0.57 | 1.8 / 29.84 | element 9 |
| 17 | 20.7081 | 2.1302 | air |  |
| 18 | 39.8829 | 3.9655 | 1.7859 / 44.2 | element 10 |
| 19 | -62.6006 | d19 | air |  |
| 20 | 97.2996 | 1 | 1.83481 / 42.71 | element 11 |
| 21 | 21.3586 | 1 | 1.63547 / 22.84 | element 12 |
| 22 | 31.8237 | d22 | air |  |
| 23 | infinity | 4.2 | 1.51633 / 64.14 |  |
| 24 | infinity | 1.9766 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 1 | 2.7466E-06 | 3.4652E-09 | -1.1234E-10 |
| 11 | 0 | -2.0116E-05 | -1.6004E-07 | 0 |
| 12 | 0 | -1.306E-05 | -1.8591E-07 | 4.2386E-10 |
| 15 | 0 | 7.3875E-05 | 2.5574E-07 | -1.2551E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28058 | mm | 0.0571 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.85 deg, position 1 | 10.8 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.22973 | mm | 0.0969 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 40.65127 | mm | 0.163 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
