# Zoom lens for a 35 mm camera, 8 elements, 36.01 to 68.3 mm, f/3.6 to 4.6

- lens: US4726666A/embodiment-14
- source: US4726666A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.01 to 68.3
- f_number: 3.6 to 4.6
- half_field_deg: 32 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A standard zoom lens for a 35 mm camera with two groups, a negative one in front and a positive one
behind. The last lens is thin and has two aspheric faces. 8 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36.01 | 3.6 | 32 | 31.5 | 38.69 |
| 2 | 49.82 | not given | not given | 13.5 | 46.75 |
| 3 | 68.3 | 4.6 | 17.5 | 0.8 | 57.53 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.036 | 1.5 | 1.70154 / 41.2 | element 1 |
| 2 | 25.402 | 2.8 | air |  |
| 3 | 46.287 | 1.4 | 1.77250 / 49.6 | element 2 |
| 4 | 30.496 | 4.9 | air |  |
| 5 | 28.093 | 2.9 | 1.80518 / 25.4 | element 3 |
| 6 | 45.282 | d6 | air |  |
| 7 | 17.776 | 4.8 | 1.60311 / 60.7 | element 4 |
| 8 | 227.43 | 2.4 | air |  |
| 9 | 17.171 | 3.2 | 1.51823 / 59.0 | element 5 |
| 10 | 45.402 | 1 | air |  |
| 11 | -568.314 | 2.6 | 1.80518 / 25.4 | element 6 |
| 12 | 16.588 | 3.2 | air |  |
| 13 | -21.963 | 1.5 | 1.49200 / 55.0 | element 7, asphere |
| 14 | -25.079 | 0.2 | air | asphere |
| 15 | 24.608 | 2 | 1.68893 / 31.1 | element 8 |
| 16 | 70.462 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 13 | -7.08017 | 2.3722E-06 | 4.95365E-07 | 2.42526E-07 | 5.175E-08 | 7.69999E-09 | 8.54876E-10 | 5.79117E-11 | -3.03218E-12 | -2.09939E-12 |
| 14 | -14.7504 | 1.55122E-05 | 4.61279E-06 | 6.24686E-07 | 6.60123E-08 | 5.75887E-09 | 3.97177E-10 | 1.78704E-11 | 7.01305E-14 | -1.28603E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.01 | mm | 0.144 | printed | table of embodiment 14 in text.md |
| f_2 | focal length | position 2 | 49.82 | mm | 0.1993 | printed | table of embodiment 14 in text.md |
| f_3 | focal length | position 3 | 68.3 | mm | 0.2732 | printed | table of embodiment 14 in text.md |
| bf_1 | back focal distance | position 1 | 38.69 | mm | 0.116 | printed | table of embodiment 14 in text.md |
| bf_2 | back focal distance | position 2 | 46.75 | mm | 0.14 | printed | table of embodiment 14 in text.md |
| bf_3 | back focal distance | position 3 | 57.53 | mm | 0.173 | printed | table of embodiment 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the exponents 4 to 12, odd ones among them, as printed.
- The printed focal lengths of the two groups, -63.3 and 36.94 mm, follow from the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
