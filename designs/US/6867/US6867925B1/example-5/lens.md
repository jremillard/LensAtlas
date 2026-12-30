# Zoom lens for a video or digital camera, 13 elements, 4.4 to 30 mm, f/3.5 to 4.5

- lens: US6867925B1/example-5
- source: US6867925B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 30
- f_number: 3.5 to 4.5
- half_field_deg: 40 to 6.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Konica for a small image sensor, with a half field of 40 degrees at the
short end. Five groups, the first positive and the second negative. 13 elements, 1 aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 3.5 | 40 | 0.5 | 37.39 | 2.36 | 7.04 | -0.0029 |
| 2 | 11.5 | 4.5 | 17 | 4.42 | 11.07 | 3.29 | 14.39 | -0.0027 |
| 3 | 30 | 4.5 | 6.5 | 21.02 | 3 | 4.13 | 20.96 | 0.0014 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.955 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 35.693 | 3.8 | 1.63854 / 55.4 | element 2 |
| 3 | 215.41 | 0.2 | air |  |
| 4 | 33.125 | 2.5 | 1.60311 / 60.7 | element 3 |
| 5 | 79.47 | d5 | air |  |
| 6 | 35.437 | 0.6 | 1.77250 / 49.6 | element 4 |
| 7 | 8.468 | 3.2 | air |  |
| 8 | 33.849 | 0.6 | 1.72916 / 54.7 | element 5 |
| 9 | 11.621 | 1.9 | air |  |
| 10 | -699.561 | 0.6 | 1.72916 / 54.7 | element 6 |
| 11 | 18.081 | 1.5 | air |  |
| 12 | 15.549 | 2.5 | 1.80518 / 25.4 | element 7 |
| 13 | 86.274 | d13 | air |  |
| 14 | 16.025 | 3 | 1.69350 / 53.2 | element 8 |
| 15 | -66.188 | 0.2 | air | asphere |
| 16 | 12.059 | 3.6 | 1.69680 / 55.5 | element 9 |
| 17 | -16.791 | 0.6 | 1.83400 / 37.2 | element 10 |
| 18 | 12.287 | 1.5 | air |  |
| 19 | 26.529 | 1 | 1.80518 / 25.4 | element 11 |
| 20 | 11.35 | 1 | air |  |
| 21 | 56.965 | 2 | 1.48749 / 70.2 | element 12 |
| 22 | -15.33 | d22 | air |  |
| 23 | 19.824 | 1.8 | 1.48749 / 70.2 | element 13 |
| 24 | -107.501 | d24 | air |  |
| 25 | infinity | 1.75 | 1.54880 / 67.0 | filter or cover plate |
| 26 | infinity | 0.2 | air |  |
| 27 | infinity | 1.75 | 1.51633 / 64.1 | filter or cover plate |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -14.162 | 2.9574E-05 | 3.5689E-07 | -1.2293E-08 | 7.8502E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.0176 | printed | Table 9 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.046 | printed | Table 9 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm between the second and the third lens group and prints its open
  diameter (4.0, 4.1, 6.5 mm at the three positions), but no distance. Surface 14, the first one
  behind it, stands for it here.
- The image lies on the last surface of the table, the back of the second filter plate, within 0.01
  mm. A cover plate and a filter stand in front of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
