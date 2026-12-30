# Zoom lens for a video or digital camera, 13 elements, 4.4 to 47 mm, f/3.5 to 5

- lens: US6867925B1/example-6
- source: US6867925B1
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 47
- f_number: 3.5 to 5
- half_field_deg: 40 to 4.3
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
| 1 | 4.4 | 3.5 | 40 | 0.5 | 48.35 | 2 | 8.89 | -0.0046 |
| 2 | 14.4 | 4.5 | 14 | 9.81 | 15.93 | 3.1 | 17.2 | -0.0017 |
| 3 | 47 | 5 | 4.3 | 22.14 | 3.5 | 3.87 | 31.19 | -0.0151 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.399 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | 36.304 | 5.2 | 1.72916 / 54.7 | element 2 |
| 3 | 318.79 | 0.2 | air |  |
| 4 | 35.552 | 2.6 | 1.60311 / 60.7 | element 3 |
| 5 | 95.428 | d5 | air |  |
| 6 | 50.592 | 0.6 | 1.80400 / 46.6 | element 4 |
| 7 | 8.62 | 4.5 | air |  |
| 8 | 52.695 | 0.6 | 1.77250 / 49.6 | element 5 |
| 9 | 18.312 | 2 | air |  |
| 10 | -68.365 | 0.6 | 1.77250 / 49.6 | element 6 |
| 11 | 22.129 | 1 | air |  |
| 12 | 18.378 | 2.7 | 1.84666 / 23.8 | element 7 |
| 13 | -2627.046 | d13 | air |  |
| 14 | 17.651 | 2.5 | 1.69359 / 53.2 | element 8 |
| 15 | -56.058 | 0.2 | air | asphere |
| 16 | 12.23 | 3.6 | 1.69680 / 55.5 | element 9 |
| 17 | -20.162 | 0.6 | 1.83400 / 37.2 | element 10 |
| 18 | 12.396 | 1.5 | air |  |
| 19 | 25.636 | 1 | 1.80518 / 25.4 | element 11 |
| 20 | 11.575 | 1 | air |  |
| 21 | 87.104 | 2 | 1.48749 / 70.2 | element 12 |
| 22 | -17.535 | d22 | air |  |
| 23 | 24.386 | 1.8 | 1.48749 / 70.2 | element 13 |
| 24 | 180.879 | d24 | air |  |
| 25 | infinity | 1.75 | 1.54880 / 67.0 | filter or cover plate |
| 26 | infinity | 0.2 | air |  |
| 27 | infinity | 1.75 | 1.51633 / 64.1 | filter or cover plate |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0.063613 | 2.5065E-05 | -4.9012E-08 | 1.0337E-08 | -2.901E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.0176 | printed | Table 11 in text.md |
| f_2 | focal length | position 2 | 14.4 | mm | 0.0576 | printed | Table 11 in text.md |
| f_3 | focal length | position 3 | 47 | mm | 0.188 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm between the second and the third lens group and prints its open
  diameter (5.2, 5.4, 8.6 mm at the three positions), but no distance. Surface 14, the first one
  behind it, stands for it here.
- In the table the glass of element 11 stands one line too high, beside the space behind surface 22.
  Read in its own line, all three printed focal lengths follow, and the image stays on the last
  surface.
- The image lies on the last surface of the table, the back of the second filter plate, within 0.01
  mm. A cover plate and a filter stand in front of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
