# Zoom lens, 15 elements, 10.51 to 107.09 mm, f/3.18 to 5.68

- lens: US8619373B2/example-9
- source: US8619373B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.51 to 107.09
- f_number: 3.18 to 5.68
- half_field_deg: 40.3 to 4.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith,
and method for manufacturing zoom lens". It has 15 elements and 3 aspheric surfaces. The focal
length is 10.51 to 107.09 mm at f/3.18 to 5.68, with a half field of 40.3 to 4.39 degrees. The table
gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d28 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.51 | 3.18 | 40.3 | 1.3 | 19.9386 | 5.2833 | 13.7275 | 0.501889 |
| 2 | 29.95 | 4.36 | 15.085 | 16.8655 | 9.2815 | 3.0201 | 28.4376 | 0.506382 |
| 3 | 70 | 5.22 | 6.65 | 30.5201 | 5.0464 | 1.9339 | 38.117 | 0.504925 |
| 4 | 107.09 | 5.68 | 4.395 | 35.2254 | 2.8 | 1.3 | 42.9973 | 0.499021 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.5605 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 42.3599 | 5.11 | 1.497 / 81.54 | element 2 |
| 3 | -444.2837 | 0.5 | air |  |
| 4 | 49.2462 | 3.14 | 1.6779 / 55.34 | element 3 |
| 5 | 211.3759 | d5 | air |  |
| 6 | 217.0511 | 1 | 1.80139 / 45.45 | element 4 |
| 7 | 11.7077 | 3.76 | air | asphere |
| 8 | -56.0613 | 0.85 | 1.788 / 47.37 | element 5 |
| 9 | 23.4667 | 0.3 | air |  |
| 10 | 17.489 | 3.65 | 1.8081 / 22.76 | element 6 |
| 11 | -30.9442 | 0.47 | air |  |
| 12 | -22.6021 | 0.85 | 1.755 / 52.32 | element 7 |
| 13 | 29.9374 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 16.2836 | 2.6 | 1.58313 / 59.37 | element 8 |
| 16 | -29.624 | 0.1 | air |  |
| 17 | 36.7304 | 2.64 | 1.497 / 81.54 | element 9 |
| 18 | -14.3984 | 0.8 | 1.883 / 40.76 | element 10 |
| 19 | 662.0052 | 1.2 | air |  |
| 20 | -15.4752 | 1 | 1.8061 / 40.73 | element 11 |
| 21 | -27.0212 | d21 | air | asphere |
| 22 | 16.8744 | 4 | 1.61881 / 63.85 | element 12 |
| 23 | -38.8949 | 0.98 | air | asphere |
| 24 | 27.5037 | 3.16 | 1.603 / 65.44 | element 13 |
| 25 | -18.8331 | 0.9 | 1.7725 / 49.6 | element 14 |
| 26 | 14.4567 | 2.44 | air |  |
| 27 | 1455.0177 | 2.08 | 1.5168 / 64.1 | element 15 |
| 28 | -23.787 | d28 | air |  |
| 29 | infinity | 1 | 1.5168 / 64.12 |  |
| 30 | infinity | 1.5 | air |  |
| 31 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 32 | infinity | 0.4 | air |  |
| 33 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.2513 | -2.8152E-05 | -3.3418E-07 | 2.6785E-09 | -6.2585E-11 |
| 21 | -9.1884 | -1.1709E-04 | -2.7202E-07 | 3.7029E-09 | -3.6895E-11 |
| 23 | 10 | 1.6447E-04 | 3.6576E-07 | -8.5004E-09 | 7.8148E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.51 | mm | 0.042 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 18.48 | mm | 0.0739 | printed | lens table of Example 9 in text.md |
| ih_1 | image height of the chief ray, magnitude | 40.3 deg, position 1 | 8.5 | mm | 0.17 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 29.95 | mm | 0.12 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 33.19 | mm | 0.133 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 42.87 | mm | 0.171 | printed | lens table of Example 9 in text.md |
| f_4 | focal length | position 4 | 107.09 | mm | 0.428 | printed | lens table of Example 9 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 47.75 | mm | 0.191 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
