# Zoom lens, 12 elements, 12.2 to 40.7 mm, f/1.9 to 2.8

- lens: US11099366B2/example-3
- source: US11099366B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.2 to 40.7
- f_number: 1.9 to 2.8
- half_field_deg: 42.6 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 12 elements and 7 aspheric surfaces. The focal length is 12.2
to 40.7 mm at f/1.9 to 2.8, with a half field of 42.6 to 14.4 degrees. The table gives 3 positions.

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
| 1 | 12.2 | 1.9 | 42.6 | 1.235 | 17.677 | 2.015 | 5.15 | 12.296 | 1.309435 |
| 2 | 22.3 | 2.9 | 26.1 | 7.127 | 6.273 | 10.446 | 12.586 | 3.753 | 1.311657 |
| 3 | 40.7 | 2.8 | 14.4 | 19.303 | 2.594 | 4.847 | 28.387 | 2.349 | 1.311403 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.049 | 1.074 | 2.0027 / 19.3 | element 1 |
| 2 | 25.373 | 5.641 | 1.8348 / 42.7 | element 2 |
| 3 | 110.958 | d3 | air |  |
| 4 | 188.807 | 1.074 | 1.7738 / 47.2 | element 3, asphere |
| 5 | 10.397 | 6.446 | air | asphere |
| 6 | -39.303 | 0.672 | 1.6968 / 55.5 | element 4 |
| 7 | 55.37 | 0.134 | air |  |
| 8 | 29.024 | 2.485 | 2.0027 / 19.3 | element 5 |
| 9 | 1027.71 | d9 | air |  |
| 10 | infinity | 1.343 | air | stop |
| 11 | 13.928 | 3.492 | 1.7433 / 49.3 | element 6, asphere |
| 12 | -96.886 | 0.134 | air | asphere |
| 13 | 15.453 | 1.209 | 1.8081 / 22.7 | element 7 |
| 14 | 10.08 | 3.895 | air |  |
| 15 | -13.665 | 0.672 | 2.001 / 29.1 | element 8 |
| 16 | 53.442 | 2.887 | 1.497 / 81.7 | element 9 |
| 17 | -19.734 | 0.134 | air |  |
| 18 | 55.578 | 3.828 | 1.7725 / 49.5 | element 10, asphere |
| 19 | -14.278 | d19 | air | asphere |
| 20 | -5325.655 | 0.806 | 1.603 / 65.4 | element 11 |
| 21 | 35.704 | d21 | air |  |
| 22 | 27.53 | 3.358 | 1.6935 / 53.2 | element 12, asphere |
| 23 | 158.402 | d23 | air |  |
| 24 | infinity | 3.21 | 1.5168 / 63.9 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -1.006E-05 | -1.1E-07 | 2.367E-09 | -1.481E-11 | 3.218E-14 |
| 5 | -0.017 | -5.867E-05 | -1.605E-07 | -1.814E-08 | 3.047E-10 | -2.24E-12 |
| 11 | -2.173 | 5.293E-05 | -1.532E-07 | 0 | 0 | 0 |
| 12 | 0 | -2.009E-06 | 9.41E-08 | 0 | 0 | 0 |
| 18 | 0 | -4.273E-05 | 7.466E-08 | 0 | 0 | 0 |
| 19 | 0 | 2E-05 | 3.68E-09 | 0 | 0 | 0 |
| 22 | 0 | -6.307E-06 | 4.267E-08 | -3.049E-10 | 1.36E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.2 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 22.3 | mm | 0.0892 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 40.7 | mm | 0.163 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.31 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.31 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.31 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
