# Zoom lens, 9 elements, 36.2 to 67.55 mm, f/4.38 to 7.66

- lens: US5353159A/example-6
- source: US5353159A
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.55
- f_number: 4.38 to 7.66
- half_field_deg: 30.85 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit compact zoom lens system". It
has 9 elements and one aspheric surface. The focal length is 36.2 to 67.55 mm at f/4.38 to 7.66,
with a half field of 30.85 to 17.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.38 | 30.85 | 3.5 | 12.226 | 6.999004 |
| 2 | 49.5 | 5.77 | 23.6 | 8.445 | 7.281 | 19.381517 |
| 3 | 67.55 | 7.66 | 17.75 | 12.226 | 3.5 | 36.108099 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.8059 | 1.4347 | 1.80518 / 25.43 | element 1 |
| 2 | 12.0223 | 2.1074 | 1.48749 / 70.2 | element 2 |
| 3 | 19.2144 | d3 | air |  |
| 4 | infinity | 1.8 | air | stop |
| 5 | -11.0194 | 1 | 1.58913 / 60.97 | element 3 |
| 6 | -31.5905 | 1.9743 | air |  |
| 7 | 243.9211 | 2.314 | 1.6398 / 34.48 | element 4 |
| 8 | -19.4003 | 0.4429 | air |  |
| 9 | 41.3266 | 1.0004 | 1.80518 / 25.43 | element 5 |
| 10 | 15.7095 | 3.9784 | 1.60729 / 59.38 | element 6 |
| 11 | -27.122 | d11 | air | asphere |
| 12 | -18.1028 | 2.2001 | 1.6398 / 34.48 | element 7 |
| 13 | -15.0688 | 0.2 | air |  |
| 14 | -50.2245 | 1.4 | 1.7725 / 49.66 | element 8 |
| 15 | -500 | 5.0002 | air |  |
| 16 | -15.3428 | 1.7 | 1.72916 / 54.68 | element 9 |
| 17 | -41.7113 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 2.1893E-05 | -1.4637E-07 | 3.9041E-09 | -4.1057E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.383 | mm | 0.0775 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.11 | mm | 0.144 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
