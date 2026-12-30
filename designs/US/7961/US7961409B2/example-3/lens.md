# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9

- lens: US7961409B2/example-3
- source: US7961409B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6 to 5.9
- half_field_deg: 38.5 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for zooming". It has 12 elements and one aspheric surface. The focal length is 18.5 to 53.4 mm at
f/3.6 to 5.9, with a half field of 38.5 to 14.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 38.5 | 31.694 | 2.6 | 10.588 | 38.293556 |
| 2 | 34.7 | 4.6 | 22.1 | 9.473 | 7.957 | 5.231 | 55.149626 |
| 3 | 53.4 | 5.9 | 14.7 | 2.002 | 12.188 | 1 | 74.822749 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.075 | 1.9 | 1.5168 / 64.12 | element 1 |
| 2 | 16 | 0.17 | 1.55389 / 38.09 | element 2 |
| 3 | 13.619 | 9.5 | air | asphere |
| 4 | -82.2133 | 1.5 | 1.5168 / 64.12 | element 3 |
| 5 | 31.2246 | 0.5 | air |  |
| 6 | 28.2589 | 2.9 | 1.72825 / 28.46 | element 4 |
| 7 | 94.9739 | d7 | air |  |
| 8 | 31.7022 | 1 | 1.80518 / 25.43 | element 5 |
| 9 | 18.6003 | 4 | 1.5168 / 64.12 | element 6 |
| 10 | -40.8517 | 4.6 | air |  |
| 11 | 23.4934 | 2 | 1.618 / 63.38 | element 7 |
| 12 | 50.1283 | d12 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | -38.605 | 2.5 | 1.85026 / 32.35 | element 8 |
| 15 | -11.2143 | 0.9 | 1.804 / 46.58 | element 9 |
| 16 | 81.8324 | 4.3 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | -169.228 | 2.9 | 1.5168 / 64.12 | element 10 |
| 19 | -26.8105 | 0.1 | air |  |
| 20 | 74.6396 | 5.6 | 1.49782 / 82.56 | element 11 |
| 21 | -16.9392 | 1 | 1.85026 / 32.35 | element 12 |
| 22 | -36.9823 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.4135E-05 | 3.2982E-08 | 7.9053E-11 | 3.8408E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.293 | mm | 0.153 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 14 | mm | 0.28 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 34.7 | mm | 0.139 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.148 | mm | 0.221 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.822 | mm | 0.299 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
