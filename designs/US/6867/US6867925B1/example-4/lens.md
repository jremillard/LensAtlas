# Zoom lens for a video or digital camera, 12 elements, 4.4 to 30 mm, f/3.5 to 4.5

- lens: US6867925B1/example-4
- source: US6867925B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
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
short end. Five groups, the first positive and the second negative. 12 elements, 2 aspheric
surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 3.5 | 40 | 0.5 | 38.38 | 4.65 | 5.16 | -0.0004 |
| 2 | 11.5 | 4.1 | 17 | 7.04 | 12.75 | 2.26 | 13.44 | 0.003 |
| 3 | 30 | 4.5 | 6.5 | 18.76 | 3.5 | 2 | 21.61 | -0.0039 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.804 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 21.084 | 6 | 1.69350 / 53.2 | element 2 |
| 3 | 236.755 | d3 | air | asphere |
| 4 | 38.483 | 0.6 | 1.77250 / 49.6 | element 3 |
| 5 | 8.173 | 3.1 | air |  |
| 6 | 30.375 | 0.6 | 1.77250 / 49.6 | element 4 |
| 7 | 11.479 | 2.2 | air |  |
| 8 | -3015.661 | 0.6 | 1.77250 / 49.6 | element 5 |
| 9 | 17.148 | 1.3 | air |  |
| 10 | 15.376 | 2.3 | 1.84666 / 23.8 | element 6 |
| 11 | 90.502 | d11 | air |  |
| 12 | 15.559 | 2.5 | 1.69350 / 53.2 | element 7 |
| 13 | -74.931 | 0.2 | air | asphere |
| 14 | 11.66 | 3.8 | 1.69680 / 55.5 | element 8 |
| 15 | -10.977 | 0.6 | 1.80610 / 40.9 | element 9 |
| 16 | 12.234 | 1.5 | air |  |
| 17 | 28.251 | 1 | 1.84666 / 23.8 | element 10 |
| 18 | 11.055 | 1 | air |  |
| 19 | 70.62 | 1.8 | 1.58913 / 61.2 | element 11 |
| 20 | -15.712 | d20 | air |  |
| 21 | 21.937 | 1.8 | 1.48749 / 70.2 | element 12 |
| 22 | -165.321 | d22 | air |  |
| 23 | infinity | 1.75 | 1.54880 / 67.0 | filter or cover plate |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 1.75 | 1.51633 / 64.1 | filter or cover plate |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 248.93 | -8.9732E-07 | -1.2514E-08 | 4.8921E-11 | -2.9352E-13 |
| 13 | 11.498 | 2.7726E-05 | 4.9722E-07 | -2.4286E-08 | 1.3688E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.0176 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.046 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm between the second and the third lens group and prints its open
  diameter (4.3, 4.3, 6.5 mm at the three positions), but no distance. Surface 12, the first one
  behind it, stands for it here.
- The image lies on the last surface of the table, the back of the second filter plate, within 0.01
  mm. A cover plate and a filter stand in front of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
