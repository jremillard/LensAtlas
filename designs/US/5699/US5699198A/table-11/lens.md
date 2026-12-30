# Zoom lens, 14 elements, 36 to 131.001 mm, f/3.6 to 4.6

- lens: US5699198A/table-11
- source: US5699198A
- example: Table 11, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131.001
- f_number: 3.6 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Internal focusing zoom lens system". It has 14
elements and one aspheric surface. The focal length is 36 to 131.001 mm at f/3.6 to 4.6. The table
gives 3 positions.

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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | not given | 2.639 | 18.243 | 14.932 | 42.712 |
| 2 | 70 | not given | not given | 17.599 | 10.076 | 12.214 | 55.151 |
| 3 | 131.001 | 4.6 | not given | 29.195 | 2.206 | 11.088 | 62.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.884 | 1.4 | 1.80518 / 25.4 | element 1 |
| 2 | 58.027 | 9.7 | 1.5186 / 70.1 | element 2 |
| 3 | -157.126 | 0.1 | air |  |
| 4 | 39.031 | 5.5 | 1.6172 / 54 | element 3 |
| 5 | 91.293 | d5 | air |  |
| 6 | 72.574 | 1.5 | 1.77279 / 49.4 | element 4 |
| 7 | 14.85 | 5.5 | air |  |
| 8 | -25.147 | 2.7 | 1.80518 / 25.4 | element 5 |
| 9 | -18.882 | 1.2 | 1.7481 / 52.3 | element 6 |
| 10 | 70.764 | 0.5 | air |  |
| 11 | 38.956 | 2.5 | 1.86074 / 23 | element 7 |
| 12 | 731.283 | d12 | air |  |
| 13 | infinity | 1.3 | air | stop |
| 14 | 158.779 | 2.5 | 1.61272 / 58.6 | element 8 |
| 15 | -66.107 | 0.1 | air |  |
| 16 | 26.962 | 6 | 1.5168 / 64.1 | element 9 |
| 17 | -25.683 | 1.5 | 1.80384 / 33.9 | element 10 |
| 18 | -11035.229 | d18 | air |  |
| 19 | 36.87 | 4.5 | 1.5186 / 70.1 | element 11 |
| 20 | -39.884 | 3 | air |  |
| 21 | 233.745 | 1.5 | 1.79668 / 45.4 | element 12 |
| 22 | 17.542 | 6 | 1.61266 / 44.4 | element 13 |
| 23 | -72.148 | 3 | air |  |
| 24 | -17.423 | 1.5 | 1.80384 / 33.9 | element 14 |
| 25 | -32.268 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.147E-06 | -2.368E-08 | 1.275E-10 | -4.418E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Table 11 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Table 11 in text.md |
| f_3 | focal length | position 3 | 131.001 | mm | 0.524 | printed | lens table of Table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the aperture stop is on the object side of the third lens group. The
  table prints it with the radius .000.
- The patent also prints the spaces for a close object, at the magnifications -0.050, -0.088 and
  -0.124 (object distances 659.974, 643.460 and 633.061).
