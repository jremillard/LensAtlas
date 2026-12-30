# Zoom lens, 4 elements, 36.22 to 57.9 mm, f/5.78 to 8.28

- lens: US5325235A/example-5
- source: US5325235A
- example: Example 5 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 57.9
- f_number: 5.78 to 8.28
- half_field_deg: 30.84 to 20.46
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 4
elements and 2 aspheric surfaces. The focal length is 36.22 to 57.9 mm at f/5.78 to 8.28, with a
half field of 30.84 to 20.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 36.22 | 5.78 | 30.84 | 3.9163 | 5.6871 | 20.59 |
| 2 | 45.8 | 6.93 | 25.25 | 5.9072 | 3.6962 | 30.93 |
| 3 | 57.9 | 8.28 | 20.46 | 7.5102 | 2.0932 | 43.92 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.4616 | 3.602 | 1.43875 / 94.97 | element 1 |
| 2 | 9.6905 | d2 | air |  |
| 3 | infinity | 2.011 | air | stop |
| 4 | -6.1952 | 1.058 | 1.7847 / 26.3 | element 2 |
| 5 | -9.1103 | 0.908 | air |  |
| 6 | 24.1212 | 2.76 | 1.4926 / 58.02 | element 3 |
| 7 | -7.5897 | d7 | air | asphere |
| 8 | -15.0885 | 1.712 | 1.4926 / 58.02 | element 4, asphere |
| 9 | 30.6442 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.1233 | 4.206E-04 | 3.875E-06 | -1.6984E-07 | 7.3604E-09 |
| 8 | 3.0304 | 2.6458E-04 | -2.9259E-06 | 7.8774E-08 | -3.5482E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 20.59 | mm | 0.21732 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 45.8 | mm | 0.183 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.93 | mm | 0.2748 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 57.9 | mm | 0.232 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 43.92 | mm | 0.3474 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 2 is 9.6905, the patent
  text has 9.6095. With this number the printed focal lengths and back focuses follow at all
  positions.
- The end of the terms of surface 7 is damaged in the text ("0.73604E-88 th surface"). It is read as
  0.73604E-8, and "8th surface" follows.
- The term A6 of surface 8 is -0.29259E-5, the patent text has +0.29259E-5. With the minus sign the
  lens is as sharp as the other examples, on the axis and over the field at all three positions;
  with the printed sign the outermost rays of the axis point miss by up to 2.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
