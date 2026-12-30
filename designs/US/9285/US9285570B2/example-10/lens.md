# Zoom lens, 13 elements, 4.33 to 20.79 mm, f/1.41 to 2.3

- lens: US9285570B2/example-10
- source: US9285570B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 20.79
- f_number: 1.41 to 2.3
- half_field_deg: 42.79 to 10.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 6 aspheric surfaces. The focal length is 4.33 to 20.79 mm at f/1.41 to
2.3, with a half field of 42.79 to 10.41 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 1.41 | 42.79 | 0.3 | 18.5 | 1.29 | 6.12 |
| 2 | 9.48 | 1.81 | 22.62 | 6.8 | 6.4 | 3.14 | 8.77 |
| 3 | 20.79 | 2.3 | 10.415 | 15.73 | 1.95 | 10.89 | 8.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.351 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 20 | 4.05 | 1.7725 / 49.6 | element 2 |
| 3 | 126.326 | d3 | air |  |
| 4 | 48.078 | 0.4 | 1.883 / 40.76 | element 3 |
| 5 | 6.638 | 4.92 | air |  |
| 6 | -17.274 | 0.4 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 60.049 | 0.39 | air | asphere |
| 8 | -120.845 | 1.33 | 1.94595 / 17.98 | element 5 |
| 9 | -32.157 | 0.1 | air |  |
| 10 | 23.594 | 1.06 | 1.94595 / 17.98 | element 6 |
| 11 | 42.083 | d11 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 9.377 | 2.52 | 1.85135 / 40.1 | element 7, asphere |
| 14 | -75.696 | 0.6 | air | asphere |
| 15 | 10.511 | 0.55 | 2.00069 / 25.46 | element 8 |
| 16 | 7.38 | 0.4 | 1.92286 / 18.9 | element 9 |
| 17 | 6.633 | 1.97 | air |  |
| 18 | -28.937 | 0.4 | 1.8081 / 22.76 | element 10 |
| 19 | 12.534 | 2.79 | 1.58913 / 61.14 | element 11 |
| 20 | -12.932 | 0.2 | air |  |
| 21 | -15.332 | 1.02 | 1.8061 / 40.92 | element 12 |
| 22 | -11.942 | d22 | air | asphere |
| 23 | 11.827 | 2.42 | 1.497 / 81.54 | element 13, asphere |
| 24 | 70 | d24 | air |  |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -5.23081E-05 | -9.36403E-07 | -2.59551E-08 | -1.67452E-09 |
| 7 | 0 | -1.61371E-04 | 2.00053E-06 | -1.86006E-07 | 1.78281E-09 |
| 13 | 0 | -1.06873E-04 | 8.6667E-07 | -3.76373E-08 | 1.09596E-09 |
| 14 | 0 | 1.84878E-04 | -6.30759E-07 | 3.67989E-08 | 0 |
| 22 | 0 | -3.16628E-05 | 3.28018E-07 | -2.59225E-08 | 0 |
| 23 | 0 | -3.63964E-05 | 1.42219E-07 | 2.20879E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 9.48 | mm | 0.0379 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 20.79 | mm | 0.0832 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Corrected misprint:** the aspheric term A10 of surface 7 is 1.78281E-09, not -1.78281E-09; the
  sign is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now at position 1 7.6, 7, 8.4, 18; at position 2 10, 7.9, 7.5, 11; at position 3
  5.5, 5.5, 6.4, 14 micrometers (rms radius); with the printed value they are 7.6, 14, 199, no
  light; 11, 12, 19, 59; 15, 17, 20, 37. No other single wrong digit, sign or power of ten in the
  table does as well, and the printed focal lengths don't depend on this value.
