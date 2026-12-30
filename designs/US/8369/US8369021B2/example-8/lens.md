# Zoom lens, 10 elements, 9.8 to 27.6 mm, f/3.63 to 6.02

- lens: US8369021B2/example-8
- source: US8369021B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.8 to 27.6
- f_number: 3.63 to 6.02
- half_field_deg: 26.65 to 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped
therewith, and method for zooming zoom lens system". It has 10 elements and one aspheric surface.
The focal length is 9.8 to 27.6 mm at f/3.63 to 6.02, with a half field of 26.65 to 9.7 degrees. The
table gives 3 positions.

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
| 1 | 9.8 | 3.63 | 26.65 | 20.25218 | 6.13977 | 4.000239 |
| 2 | 16.4 | 4.51 | 16.2 | 8.32372 | 12.62652 | 4.000425 |
| 3 | 27.6 | 6.02 | 9.7 | 1.13626 | 23.63435 | 4.000888 |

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
| 9 | infinity | 0.5 | air | stop |
| 10 | 13.4448 | 1.594 | 1.6968 / 55.5 | element 5 |
| 11 | 59.947 | 1 | air |  |
| 12 | 12.9107 | 2 | 1.603 / 65.5 | element 6 |
| 13 | -106.208 | 1 | 1.90366 / 31.3 | element 7 |
| 14 | 21.0886 | 3.7407 | air |  |
| 15 | 21.1966 | 3 | 1.49782 / 82.6 | element 8 |
| 16 | -14.8929 | 1 | 1.8061 / 40.4 | element 9 |
| 17 | -51.6483 | d17 | air | asphere |
| 18 | 3781.778 | 2.6 | 1.48749 / 70.5 | element 10 |
| 19 | -55.1517 | 2.1874 | air |  |
| 20 | infinity | 3.26 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -155.3886 | 4.4581E-05 | 5.19E-06 | 1.2297E-08 | -2.6833E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.8 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 16.4 | mm | 0.0656 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 27.6 | mm | 0.11 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
