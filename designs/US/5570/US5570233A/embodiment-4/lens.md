# Zoom lens, 10 elements, 8.2 to 80 mm, f/1.84 to 2.33

- lens: US5570233A/embodiment-4
- source: US5570233A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.2 to 80
- f_number: 1.84 to 2.33
- half_field_deg: 27 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 10
elements and 3 aspheric surfaces. The focal length is 8.2 to 80 mm at f/1.84 to 2.33, with a half
field of 27 to 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.2 | 1.84 | 27 | 1 | 10.691 | 7.287 | 3.482 | 6.214 | 1.989598 |
| 2 | 25.612 | not given | 9.3 | 18.19 | 4.698 | 4 | 3.863 | 9.119 | 1.991066 |
| 3 | 80 | 2.33 | 3 | 28.9 | 1 | 2 | 13.982 | 1 | 1.989187 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.2119 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 31.4943 | 4.8 | 1.56873 / 63.16 | element 2 |
| 3 | -688.771 | 0.15 | air |  |
| 4 | 30.1869 | 3.4 | 1.60311 / 60.7 | element 3 |
| 5 | 116.1649 | d5 | air |  |
| 6 | 116.1422 | 1 | 1.85026 / 32.28 | element 4 |
| 7 | 7.2333 | 2.65 | air |  |
| 8 | -16.2486 | 1 | 1.48749 / 70.2 | element 5 |
| 9 | 7.7276 | 2.8 | 1.84666 / 23.78 | element 6 |
| 10 | 46.5144 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 9.4559 | 4.4 | 1.6779 / 55.33 | element 7, asphere |
| 13 | -103.5192 | 0.15 | air |  |
| 14 | 12.2391 | 2.8 | 1.60311 / 60.7 | element 8 |
| 15 | 86.5864 | 0.14 | air |  |
| 16 | 121.8855 | 0.9 | 1.84666 / 23.78 | element 9 |
| 17 | 6.3995 | d17 | air |  |
| 18 | 11.0973 | 3.4 | 1.6779 / 55.33 | element 10, asphere |
| 19 | -96.437 | d19 | air |  |
| 20 | infinity | 5.55 | 1.51633 / 64.15 | plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 6.9288E-05 | 5.6374E-07 | 2.2489E-08 | 6.0499E-10 |
| 12 | 0 | -1.2378E-04 | -4.3198E-07 | -1.4125E-08 | -2.3172E-11 |
| 18 | 0 | -8.828E-05 | -1.3019E-06 | 8.0155E-08 | -1.1914E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.2 | mm | 0.0328 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 25.612 | mm | 0.36 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle focal length is printed as 25.612, but follows as 25.30 from the distances. The image
  stays in place within 0.002 mm at all three positions, so the distances are right and the printed
  value is nominal.
- The table was read by an AI from the text of the patent and traced before it was taken.
