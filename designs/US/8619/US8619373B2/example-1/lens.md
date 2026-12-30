# Zoom lens, 15 elements, 10.51 to 107.09 mm, f/3.41 to 5.92

- lens: US8619373B2/example-1
- source: US8619373B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.51 to 107.09
- f_number: 3.41 to 5.92
- half_field_deg: 40.37 to 4.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith,
and method for manufacturing zoom lens". It has 15 elements and 3 aspheric surfaces. The focal
length is 10.51 to 107.09 mm at f/3.41 to 5.92, with a half field of 40.37 to 4.46 degrees. The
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
| 1 | 10.51 | 3.41 | 40.37 | 1.3 | 23.2 | 2.9 | 10.9749 | 0.49993 |
| 2 | 26.91 | 4.56 | 17.05 | 15.9163 | 11.5316 | 1.8152 | 23.5797 | 0.500002 |
| 3 | 70 | 5.6 | 6.785 | 32.2603 | 5.5576 | 1.3998 | 34.5074 | 0.500134 |
| 4 | 107.09 | 5.92 | 4.465 | 37.7051 | 2.8 | 1.3 | 37.9749 | 0.500148 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.1581 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 40.062 | 5.6 | 1.497 / 81.54 | element 2 |
| 3 | 423.5882 | 0.5 | air |  |
| 4 | 46.1934 | 3.35 | 1.6779 / 55.34 | element 3 |
| 5 | 182.2832 | d5 | air |  |
| 6 | 61.2018 | 1.2 | 1.80139 / 45.46 | element 4 |
| 7 | 9.3577 | 4.6 | air | asphere |
| 8 | -27.3674 | 0.85 | 1.788 / 47.37 | element 5 |
| 9 | 41.1686 | 0.3 | air |  |
| 10 | 22.0377 | 3.15 | 1.8081 / 22.76 | element 6 |
| 11 | -32.191 | 0.65 | air |  |
| 12 | -19.7165 | 0.85 | 1.755 / 52.32 | element 7 |
| 13 | -407.6339 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 14.8924 | 2.6 | 1.603 / 65.44 | element 8 |
| 16 | -40.4513 | 0.1 | air |  |
| 17 | 17.4716 | 3.45 | 1.497 / 81.54 | element 9 |
| 18 | -21.2482 | 1.45 | 1.883 / 40.76 | element 10 |
| 19 | 39.7309 | 1.75 | air |  |
| 20 | -17.0463 | 1 | 1.80139 / 45.46 | element 11 |
| 21 | -51.3354 | d21 | air | asphere |
| 22 | 18.236 | 4 | 1.61881 / 63.86 | element 12 |
| 23 | -34.0096 | 0.6 | air | asphere |
| 24 | 48.8072 | 3 | 1.603 / 65.44 | element 13 |
| 25 | -12.3504 | 1.2 | 1.755 / 52.32 | element 14 |
| 26 | 13.7843 | 2 | air |  |
| 27 | 16.925 | 2.85 | 1.5168 / 64.12 | element 15 |
| 28 | -87.6437 | d28 | air |  |
| 29 | infinity | 1 | 1.5168 / 64.12 |  |
| 30 | infinity | 1.5 | air |  |
| 31 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 32 | infinity | 0.4 | air |  |
| 33 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.0421 | -2.9241E-05 | -5.0127E-07 | 8.6241E-09 | -1.7709E-10 |
| 21 | 10 | -4.3022E-05 | -9.3099E-07 | 1.0189E-08 | -7.0307E-11 |
| 23 | 10 | 2.1147E-04 | 1.2036E-06 | -1.5877E-08 | 2.137E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.51 | mm | 0.042 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.73 | mm | 0.0629 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 40.37 deg, position 1 | 8.5 | mm | 0.17 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 26.91 | mm | 0.108 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 28.33 | mm | 0.113 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 39.26 | mm | 0.157 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 107.09 | mm | 0.428 | printed | lens table of Example 1 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 42.73 | mm | 0.171 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
