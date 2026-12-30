# Zoom lens, 10 elements, 8 to 24 mm, f/3.3 to 5.21

- lens: US8369021B2/example-2
- source: US8369021B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 24
- f_number: 3.3 to 5.21
- half_field_deg: 32.15 to 11.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped
therewith, and method for zooming zoom lens system". It has 10 elements and 2 aspheric surfaces. The
focal length is 8 to 24 mm at f/3.3 to 5.21, with a half field of 32.15 to 11.15 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 8 | 3.3 | 32.15 | 25.18977 | 4.90615 | 5.000095 |
| 2 | 16 | 4.25 | 16.65 | 6.77854 | 12.96628 | 5.000224 |
| 3 | 24 | 5.21 | 11.15 | 0.64146 | 21.0264 | 5.000454 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.9747 | 2 | 1.64 / 60.2 | element 1 |
| 2 | -68.982 | 0.1 | air |  |
| 3 | 100.0798 | 1 | 1.835 / 43 | element 2 |
| 4 | 8.8788 | 3.2 | air |  |
| 5 | -99.6193 | 1 | 1.5168 / 64.2 | element 3 |
| 6 | 26.1734 | 0.6 | air |  |
| 7 | 14.2994 | 2 | 1.84666 / 23.8 | element 4 |
| 8 | 36.0022 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 19.556 | 1.594 | 1.6968 / 55.5 | element 5, asphere |
| 11 | 35.4609 | 1 | air |  |
| 12 | 10.0466 | 2 | 1.603 / 65.5 | element 6 |
| 13 | -55.2194 | 1 | 1.90366 / 31.3 | element 7 |
| 14 | 24.6419 | 3.7407 | air |  |
| 15 | 17.1346 | 3 | 1.49782 / 82.6 | element 8 |
| 16 | -18.8985 | 1 | 1.8061 / 40.4 | element 9 |
| 17 | -49.4502 | d17 | air | asphere |
| 18 | 24.8074 | 2.6 | 1.48749 / 70.5 | element 10 |
| 19 | 31.8764 | 2.1868 | air |  |
| 20 | infinity | 3.26 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -1.0005 | 3.3262E-05 | -1.3986E-06 | 6.6882E-08 | 1.1377E-10 |
| 17 | -154.5916 | 4.176E-05 | 4.396E-06 | -1.8593E-08 | -2.2389E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
