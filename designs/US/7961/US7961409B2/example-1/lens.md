# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.7 to 6.1

- lens: US7961409B2/example-1
- source: US7961409B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.7 to 6.1
- half_field_deg: 38.7 to 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for zooming". It has 12 elements and 2 aspheric surfaces. The focal length is 18.5 to 53.4 mm at
f/3.7 to 6.1, with a half field of 38.7 to 14.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.7 | 38.7 | 31.694 | 2.6 | 15.164 | 37.624283 |
| 2 | 34.7 | 4.7 | 22.2 | 9.473 | 7.957 | 9.807 | 54.432262 |
| 3 | 53.4 | 6.1 | 14.8 | 2.002 | 12.188 | 5.576 | 74.106503 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.6711 | 1.9 | 1.5168 / 64.12 | element 1 |
| 2 | 16.196 | 0.15 | 1.55389 / 38.09 | element 2 |
| 3 | 13.6679 | 9.2 | air | asphere |
| 4 | -108.01 | 1.5 | 1.5168 / 64.12 | element 3 |
| 5 | 25.3227 | 1.2 | air |  |
| 6 | 24.5263 | 2.9 | 1.71736 / 29.52 | element 4 |
| 7 | 66.3231 | d7 | air |  |
| 8 | 28.305 | 1 | 1.79504 / 28.69 | element 5 |
| 9 | 16.5196 | 3.8 | 1.5168 / 64.12 | element 6 |
| 10 | -40.0046 | 5.9 | air |  |
| 11 | 23.3582 | 2.4 | 1.5186 / 69.89 | element 7 |
| 12 | 46.9081 | d12 | air |  |
| 13 | infinity | 0.4 | air | stop |
| 14 | -37.8179 | 2.4 | 1.85026 / 32.35 | element 8, asphere |
| 15 | -12.0629 | 1 | 1.804 / 46.58 | element 9 |
| 16 | 99.4328 | d16 | air |  |
| 17 | -345.92 | 2.5 | 1.5168 / 64.12 | element 10 |
| 18 | -23.826 | 0.1 | air |  |
| 19 | 61.6524 | 5.7 | 1.48749 / 70.45 | element 11 |
| 20 | -17.9642 | 1 | 1.85026 / 32.35 | element 12 |
| 21 | -49.0586 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.7914E-05 | 5.5403E-08 | -4.7221E-11 | 1.0722E-12 |
| 14 | -1 | -2.1349E-06 | -1.7205E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.624 | mm | 0.15 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.7 deg, position 1 | 14 | mm | 0.28 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 34.7 | mm | 0.139 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.431 | mm | 0.218 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.106 | mm | 0.296 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
