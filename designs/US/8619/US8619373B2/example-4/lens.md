# Zoom lens, 16 elements, 10.51 to 107.09 mm, f/3.09 to 5.91

- lens: US8619373B2/example-4
- source: US8619373B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.51 to 107.09
- f_number: 3.09 to 5.91
- half_field_deg: 40.38 to 4.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith,
and method for manufacturing zoom lens". It has 16 elements and 3 aspheric surfaces. The focal
length is 10.51 to 107.09 mm at f/3.09 to 5.91, with a half field of 40.38 to 4.42 degrees. The
table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d29 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.51 | 3.09 | 40.375 | 1.3 | 18.4655 | 4.5056 | 14.8166 | 0.500177 |
| 2 | 26.5 | 4.29 | 17.22 | 12.8162 | 8.0479 | 2.8181 | 29.2033 | 0.500139 |
| 3 | 70 | 5.46 | 6.71 | 30.2193 | 3.3238 | 1.7954 | 42.1507 | 0.500038 |
| 4 | 107.09 | 5.91 | 4.42 | 35.9709 | 1.3 | 1.3 | 46.7791 | 0.500095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.9234 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 41.4487 | 4.3 | 1.497 / 81.54 | element 2 |
| 3 | -1095.0606 | 0.5 | air |  |
| 4 | 50.3782 | 2.65 | 1.64 / 60.08 | element 3 |
| 5 | 210.9338 | d5 | air |  |
| 6 | 250 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 220.8785 | 1.2 | 1.816 / 46.62 | element 5 |
| 8 | 10.5756 | 3.58 | air |  |
| 9 | -42.1978 | 0.85 | 1.816 / 46.62 | element 6 |
| 10 | 19.2084 | 0.1 | air |  |
| 11 | 16.8043 | 3.45 | 1.84666 / 23.78 | element 7 |
| 12 | -32.5573 | 0.3 | air |  |
| 13 | -32.6346 | 0.85 | 1.755 / 52.32 | element 8 |
| 14 | 47.6411 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 16.3033 | 2.45 | 1.60311 / 60.64 | element 9 |
| 17 | -31.1607 | 0.1 | air |  |
| 18 | 33.1851 | 2.45 | 1.497 / 81.54 | element 10 |
| 19 | -15.5536 | 0.8 | 1.883 / 40.76 | element 11 |
| 20 | 325.4851 | 1.55 | air |  |
| 21 | -14.2228 | 1 | 1.80139 / 45.45 | element 12 |
| 22 | -30.6056 | d22 | air | asphere |
| 23 | 16.2509 | 3.5 | 1.61881 / 63.85 | element 13 |
| 24 | -36.1517 | 0.5 | air | asphere |
| 25 | 21.4327 | 3 | 1.603 / 65.44 | element 14 |
| 26 | -20.2471 | 0.9 | 1.7725 / 49.6 | element 15 |
| 27 | 13.6451 | 1.3 | air |  |
| 28 | -169.7512 | 2 | 1.48749 / 70.23 | element 16 |
| 29 | -20.6001 | d29 | air |  |
| 30 | infinity | 1 | 1.5168 / 64.12 |  |
| 31 | infinity | 1.5 | air |  |
| 32 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 33 | infinity | 0.4 | air |  |
| 34 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 10 | 1.3146E-05 | -1.0696E-07 | 1.6163E-10 | 1.3273E-14 |
| 22 | -1.5287 | -9.7684E-05 | -7.5194E-07 | 1.0715E-08 | -8.3651E-11 |
| 24 | 10 | 2.0568E-04 | 4.2479E-07 | -1.2045E-08 | 1.0677E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.51 | mm | 0.042 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 19.57 | mm | 0.0783 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 40.375 deg, position 1 | 8.5 | mm | 0.17 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 26.5 | mm | 0.106 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 33.96 | mm | 0.136 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 46.9 | mm | 0.188 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 107.09 | mm | 0.428 | printed | lens table of Example 4 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 51.53 | mm | 0.206 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
