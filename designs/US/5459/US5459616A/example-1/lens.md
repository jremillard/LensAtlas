# Zoom lens, 6 elements, 39.33 to 67.55 mm, f/4.66 to 8

- lens: US5459616A/example-1
- source: US5459616A
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 67.55
- f_number: 4.66 to 8
- half_field_deg: 28.77 to 17.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system". It has 6
elements and one aspheric surface. The focal length is 39.33 to 67.55 mm at f/4.66 to 8, with a half
field of 28.77 to 17.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.66 | 28.775 | 12.041 | 9.765474 |
| 2 | 51.54 | 6.1 | 22.74 | 6.908 | 22.418019 |
| 3 | 67.55 | 8 | 17.73 | 2.989 | 39.009633 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.616 | 2.5 | 1.6968 / 56.49 | element 1 |
| 2 | 73.149 | 1.3 | air |  |
| 3 | -20.43 | 1.2 | 1.834 / 37.16 | element 2 |
| 4 | 29.22 | 1.79 | air |  |
| 5 | 186.968 | 3.91 | 1.51633 / 64.15 | element 3 |
| 6 | -14.823 | 0.15 | air |  |
| 7 | 41.447 | 2 | 1.54072 / 47.2 | element 4 |
| 8 | -42.136 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -23.879 | 2.5 | 1.49241 / 57.66 | element 5, asphere |
| 11 | -18.668 | 6.32 | air |  |
| 12 | -11.822 | 1.6 | 1.72916 / 54.68 | element 6 |
| 13 | -36.399 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -0.0036 | 3.4157E-05 | 2.737E-07 | 4.6638E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.77 | mm | 0.0391 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 51.54 | mm | 0.206 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.42 | mm | 0.0897 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.01 | mm | 0.156 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
