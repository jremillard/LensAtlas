# Zoom lens, 15 elements, 10.51 to 107.09 mm, f/3.07 to 5.83

- lens: US8619373B2/example-3
- source: US8619373B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.51 to 107.09
- f_number: 3.07 to 5.83
- half_field_deg: 40.41 to 4.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith,
and method for manufacturing zoom lens". It has 15 elements and 3 aspheric surfaces. The focal
length is 10.51 to 107.09 mm at f/3.07 to 5.83, with a half field of 40.41 to 4.45 degrees. The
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
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d28 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.51 | 3.07 | 40.41 | 1.3 | 18.3381 | 4 | 15.8766 | 0.500066 |
| 2 | 16.5 | 3.53 | 26.59 | 7.0203 | 12.341 | 3.0748 | 21.9466 | 0.500055 |
| 3 | 41 | 4.63 | 11.29 | 21.7084 | 5.9452 | 1.7579 | 35.0784 | 0.499939 |
| 4 | 107.09 | 5.83 | 4.445 | 34.3815 | 1.3 | 0.5 | 48.3185 | 0.499869 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.948 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 43.6565 | 4.3 | 1.497 / 81.54 | element 2 |
| 3 | -386.1029 | 0.5 | air |  |
| 4 | 43.71 | 2.65 | 1.64 / 60.08 | element 3 |
| 5 | 112.1795 | d5 | air |  |
| 6 | 54885.392 | 1 | 1.80139 / 45.45 | element 4 |
| 7 | 10.5338 | 3.58 | air | asphere |
| 8 | -76.2868 | 0.85 | 1.816 / 46.62 | element 5 |
| 9 | 20.0765 | 0.1 | air |  |
| 10 | 17.8807 | 3.65 | 1.8081 / 22.76 | element 6 |
| 11 | -26.7256 | 0.45 | air |  |
| 12 | -23.1129 | 0.85 | 1.7725 / 49.6 | element 7 |
| 13 | 55.6994 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 16.2624 | 2.45 | 1.60311 / 60.64 | element 8 |
| 16 | -31.8849 | 0.1 | air |  |
| 17 | 30.4987 | 2.55 | 1.497 / 81.54 | element 9 |
| 18 | -17.5829 | 0.8 | 1.883 / 40.76 | element 10 |
| 19 | 80.4259 | 1.8 | air |  |
| 20 | -12.1903 | 1 | 1.8061 / 40.73 | element 11 |
| 21 | -20.5989 | d21 | air | asphere |
| 22 | 18.0823 | 3.5 | 1.61881 / 63.85 | element 12 |
| 23 | -29.2315 | 0.5 | air | asphere |
| 24 | 27.0281 | 3 | 1.603 / 65.44 | element 13 |
| 25 | -18.4995 | 0.9 | 1.7725 / 49.6 | element 14 |
| 26 | 15.2175 | 1.3 | air |  |
| 27 | -155.5751 | 2 | 1.51633 / 64.14 | element 15 |
| 28 | -18.8809 | d28 | air |  |
| 29 | infinity | 1 | 1.5168 / 64.12 |  |
| 30 | infinity | 1.5 | air |  |
| 31 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 32 | infinity | 0.4 | air |  |
| 33 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.1144 | -4.746E-05 | -5.7358E-07 | 4.5188E-09 | -1.2043E-10 |
| 21 | -3.1097 | -1.1711E-04 | -7.4538E-07 | 9.1645E-09 | -8.6943E-11 |
| 23 | -2.4131 | 1.4997E-04 | 3.4591E-07 | -1.3285E-08 | 1.1071E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.51 | mm | 0.042 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 20.63 | mm | 0.0825 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 40.41 deg, position 1 | 8.5 | mm | 0.17 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16.5 | mm | 0.066 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 26.7 | mm | 0.107 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 41 | mm | 0.164 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 39.83 | mm | 0.159 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 107.09 | mm | 0.428 | printed | lens table of Example 3 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 53.07 | mm | 0.212 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
