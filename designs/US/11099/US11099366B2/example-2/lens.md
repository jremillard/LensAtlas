# Zoom lens, 12 elements, 12.2 to 40.7 mm, f/1.9 to 2.9

- lens: US11099366B2/example-2
- source: US11099366B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.2 to 40.7
- f_number: 1.9 to 2.9
- half_field_deg: 42.6 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 12 elements and 7 aspheric surfaces. The focal length is 12.2
to 40.7 mm at f/1.9 to 2.9, with a half field of 42.6 to 14.4 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.2 | 1.9 | 42.6 | 0.824 | 19.217 | 2.015 | 4.966 | 8.65 | 2.537248 |
| 2 | 22.3 | 2.9 | 26.1 | 7.259 | 6.624 | 6.335 | 12.657 | 3.8 | 2.537332 |
| 3 | 40.7 | 2.9 | 14.4 | 20.119 | 2.015 | 2.952 | 25.303 | 3.114 | 2.539225 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.635 | 1.074 | 1.946 / 18 | element 1 |
| 2 | 28.013 | 5.372 | 1.804 / 46.6 | element 2 |
| 3 | 114.144 | d3 | air |  |
| 4 | 87.223 | 1.074 | 1.8514 / 40.1 | element 3, asphere |
| 5 | 11.136 | 6.849 | air | asphere |
| 6 | -42.8 | 0.672 | 1.6968 / 55.5 | element 4 |
| 7 | 58.836 | 0.134 | air |  |
| 8 | 29.612 | 2.552 | 2.0027 / 19.3 | element 5 |
| 9 | 677.09 | d9 | air |  |
| 10 | infinity | 1.343 | air | stop |
| 11 | 14.44 | 3.76 | 1.7433 / 49.3 | element 6, asphere |
| 12 | -172.482 | 0.134 | air | asphere |
| 13 | 13.667 | 2.283 | 1.795 / 28.7 | element 7 |
| 14 | 9.434 | 3.358 | air |  |
| 15 | -17.037 | 0.672 | 1.7552 / 27.6 | element 8 |
| 16 | 13.246 | 3.492 | 1.497 / 81.7 | element 9 |
| 17 | -55.668 | 0.134 | air |  |
| 18 | 28.527 | 3.358 | 1.7725 / 49.6 | element 10, asphere |
| 19 | -16.687 | d19 | air | asphere |
| 20 | -131.12 | 0.806 | 1.603 / 65.4 | element 11 |
| 21 | 32.989 | d21 | air |  |
| 22 | 25.536 | 4.029 | 1.6935 / 53.2 | element 12, asphere |
| 23 | 277.466 | d23 | air |  |
| 24 | infinity | 1.35 | 1.5168 / 63.9 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -2.244E-05 | 2.093E-08 | 1.088E-09 | -7.741E-12 | 1.64E-14 |
| 5 | -0.043 | -5.462E-05 | -1.346E-07 | -7.444E-09 | 1.18E-10 | -8.246E-13 |
| 11 | 0.121 | -3.99E-05 | -1.142E-07 | 0 | 0 | 0 |
| 12 | 0 | -7.117E-06 | 1.245E-07 | 0 | 0 | 0 |
| 18 | 0 | -4.823E-05 | 1.325E-07 | 0 | 0 | 0 |
| 19 | 0 | 1.58E-05 | -6.115E-08 | 0 | 0 | 0 |
| 22 | 0 | -8.61E-06 | 9.38E-08 | -5.728E-10 | 1.509E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.2 | mm | 0.05 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 22.3 | mm | 0.0892 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 40.7 | mm | 0.163 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.54 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.54 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.54 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
