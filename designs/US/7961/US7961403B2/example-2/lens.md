# Zoom lens, 11 elements, 5.52 to 11.27 mm, f/3.6 to 4.06

- lens: US7961403B2/example-2
- source: US7961403B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.52 to 11.27
- f_number: 3.6 to 4.06
- half_field_deg: 32.36 to 18.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and one aspheric surface. The focal length is 5.52 to 11.27
mm at f/3.6 to 4.06, with a half field of 32.36 to 18.98 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.52 | 3.6 | 32.36 | 0.6 | 22.86 | 1.84 | 2.23 | 8.36 |
| 2 | 21.79 | 4.39 | 10.08 | 14.78 | 7.16 | 2.13 | 2.09 | 14.7 |
| 3 | 69.1 | 4.66 | 3.21 | 23.86 | 2 | 2.82 | 10.22 | 8.43 |
| 4 | 39.94 | 4.48 | 5.54 | 20.28 | 3.74 | 2.5 | 3.56 | 14.5 |
| 5 | 11.27 | 4.06 | 18.98 | 8.1 | 12.95 | 1.9 | 2.8 | 11.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.323 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 22.95 | 4.5 | 1.6968 / 55.5 | element 2 |
| 3 | 166.497 | 0.2 | air |  |
| 4 | 31.714 | 2.5 | 1.713 / 53.9 | element 3 |
| 5 | 93.247 | d5 | air |  |
| 6 | -559.441 | 1 | 1.834 / 37.2 | element 4 |
| 7 | 6.763 | 2.9 | air |  |
| 8 | -24.286 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 19.578 | 0.2 | air |  |
| 10 | 12.694 | 1.9 | 1.92286 / 18.9 | element 6 |
| 11 | 79.126 | d11 | air |  |
| 12 | infinity | 1.75 | air |  |
| 13 | 8.842 | 1.9 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -48.359 | 4 | air |  |
| 15 | 28.901 | 0.5 | 1.84666 / 23.9 | element 8 |
| 16 | 8.059 | 0.3 | air |  |
| 17 | 16.07 | 1.4 | 1.51633 / 64.1 | element 9 |
| 18 | -35.157 | 1 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | -64.639 | 0.55 | 1.48749 / 70.2 | element 10 |
| 21 | -247.351 | d21 | air |  |
| 22 | 13.891 | 2 | 1.60311 / 60.6 | element 11 |
| 23 | -1228.224 | d23 | air |  |
| 24 | infinity | 1 | 1.49831 / 65.1 |  |
| 25 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.82414 | -4.18452E-05 | -3.86514E-07 | 2.43674E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.52 | mm | 0.0221 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.53 | mm | 0.0381 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 21.79 | mm | 0.0872 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.87 | mm | 0.0635 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 69.1 | mm | 0.276 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 39.94 | mm | 0.16 | printed | lens table of Example 2 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 15.67 | mm | 0.0627 | printed | lens table of Example 2 in text.md |
| f_5 | focal length | position 5 | 11.27 | mm | 0.0451 | printed | lens table of Example 2 in text.md |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 12.86 | mm | 0.0514 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
