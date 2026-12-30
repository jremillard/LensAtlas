# Zoom lens, 9 elements, 4.4 to 21.2 mm, f/2.43 to 3.85

- lens: US9329371B2/example-4
- source: US9329371B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.4 to 21.2
- f_number: 2.43 to 3.85
- half_field_deg: 44.25 to 10.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method of
manufacturing zoom lens". It has 9 elements and 6 aspheric surfaces. The focal length is 4.4 to 21.2
mm at f/2.43 to 3.85, with a half field of 44.25 to 10.58 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.40002 | 2.43156 | 44.2523 | 0.49807 | 22.18679 | 6.17678 | 2.49497 | 0.600154 |
| 2 | 6.95003 | 2.75232 | 31.2953 | 4.18722 | 13.00892 | 7.20589 | 3.86506 | 0.600369 |
| 3 | 11.94996 | 3.18815 | 18.4559 | 12.31924 | 6.87625 | 9.05623 | 5.63932 | 0.600519 |
| 4 | 21.19996 | 3.84569 | 10.5803 | 21.40722 | 3.3095 | 14.11032 | 6.52962 | 0.600626 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.0693 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 37.678 | 3.15 | 1.76802 / 49.23 | element 2 |
| 3 | -543.3419 | d3 | air | asphere |
| 4 | 81.3891 | 0.8 | 1.8061 / 40.71 | element 3 |
| 5 | 7.1092 | 4.6 | air | asphere |
| 6 | -28.8036 | 0.4 | 1.882997 / 40.76 | element 4 |
| 7 | 35.1263 | 0.2 | air |  |
| 8 | 17.7515 | 2 | 1.94595 / 17.98 | element 5 |
| 9 | 683.8801 | d9 | air |  |
| 10 | infinity | 0.3 | air | stop |
| 11 | 7.0892 | 2.4 | 1.59201 / 67.05 | element 6, asphere |
| 12 | -23.8459 | 0.2 | air | asphere |
| 13 | 7.3482 | 2 | 1.754999 / 52.32 | element 7 |
| 14 | -8.053 | 0.4 | 1.800999 / 34.97 | element 8 |
| 15 | 4.4024 | d15 | air |  |
| 16 | 12.5 | 2 | 1.7433 / 49.32 | element 9, asphere |
| 17 | 68.9906 | d17 | air | asphere |
| 18 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.6 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 5.6981E-08 | 1.3328E-10 | 0 |
| 5 | 0 | -4.347E-05 | 1.6296E-06 | -3.6231E-08 |
| 11 | 0 | -2.4881E-04 | 0 | 0 |
| 12 | 0 | 1.7432E-04 | 1.7562E-06 | 0 |
| 16 | 0 | -1.1121E-04 | 1.2301E-07 | 0 |
| 17 | 0 | -1.1049E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.40002 | mm | 0.0176 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59988 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 44.2523 deg, position 1 | 3.65 | mm | 0.073 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 6.95003 | mm | 0.0278 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59999 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 11.94996 | mm | 0.0478 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59997 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 21.19996 | mm | 0.0848 | printed | lens table of Example 4 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.59978 | mm | 0.0106 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
