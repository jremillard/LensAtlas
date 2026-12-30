# Zoom lens, 7 elements, 36.37 to 68.18 mm, f/5.6 to 10.5

- lens: US5995299A/embodiment-5
- source: US5995299A
- example: Fifth embodiment, TABLE 9 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.37 to 68.18
- f_number: 5.6 to 10.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
7 elements and 2 aspheric surfaces. The focal length is 36.37 to 68.18 mm at f/5.6 to 10.5. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d9 | d15 |
|---|---|---|---|---|
| 1 | 36.37 | 5.6 | 4.3212 | 9.2869 |
| 2 | 68.18 | 10.5 | 1.701 | 30.02 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.888 | 2 | 1.51823 / 58.96 | element 1 |
| 2 | 57.476 | 0.4 | air |  |
| 3 | -22.883 | 2.14 | 1.883 / 40.8 | element 2 |
| 4 | 6.932 | 0.06 | air | asphere |
| 5 | 7.697 | 1.86 | 1.497 / 81.61 | element 3 |
| 6 | -15.643 | 1.57 | air |  |
| 7 | 204.291 | 1.58 | 1.6165 / 30.96 | element 4 |
| 8 | -11.431 | 0.78 | air |  |
| 9 | infinity | d9 | air |  |
| 10 | -24.897 | 1.85 | 1.67742 / 28.52 | element 5 |
| 11 | -12.637 | 1.9 | air | asphere |
| 12 | -7.73 | 1.17 | 1.883 / 40.8 | element 6 |
| 13 | -19.123 | 2.25 | air |  |
| 14 | -7.37 | 1.5 | 1.883 / 40.8 | element 7 |
| 15 | -13.353 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.63755176 | 2.938219693E-04 | -5.878737014E-06 | 9.549890177E-07 | -5.609019098E-08 |
| 11 | 1.29130022 | -2.119376201E-04 | -2.308779558E-06 | -1.169994613E-07 | 6.40815876E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.37 | mm | 0.145 | printed | Fifth embodiment, TABLE 9 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.2869 | mm | 0.21822 | printed | Fifth embodiment, TABLE 9 in text.md |
| f_2 | focal length | position 2 | 68.18 | mm | 0.273 | printed | Fifth embodiment, TABLE 9 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.02 | mm | 0.40908 | printed | Fifth embodiment, TABLE 9 in text.md |
| fg1 | focal length of the first lens group, surfaces 1 to 8 |  | 17.72 | mm | 0.142 | printed | TABLE 13 in text.md: f1/fw = 0.4871 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: calculated. The patent prints Ldw/fw and Ldw/LY in table 13; they give LY = 43.26 mm, the
  diagonal of 35 mm film. (The text calls LY the maximum image height.)
- The flat surface in front of the variable space has no lens; it is probably the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
