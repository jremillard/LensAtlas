# Zoom lens, 7 elements, 5.4 to 15.6 mm, f/2.57 to 4.2

- lens: US6229655B1/example-15
- source: US6229655B1
- example: Example 15, table 15 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.4 to 15.6
- f_number: 2.57 to 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 4
aspheric surfaces. The focal length is 5.4 to 15.6 mm at f/2.57 to 4.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d11 | d15 |
|---|---|---|---|---|---|
| 1 | 5.4 | 2.57 | 22.572 | 2.74 | 2.280285 |
| 2 | 8.4 | 3.04 | 11.179 | 5.844 | 2.272476 |
| 3 | 15.6 | 4.2 | 1.713 | 13.277 | 2.255302 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.564 | 1.6 | 1.5251 / 56.38 | element 1, asphere |
| 2 | 7.185 | 3.5 | air | asphere |
| 3 | 10.666 | 2.344 | 1.75 / 25.14 | element 2 |
| 4 | 17.516 | d4 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | 8 | 2.941 | 1.8042 / 46.5 | element 3 |
| 7 | -8.598 | 0.01 | 1.514 / 42.83 | element 4 |
| 8 | -8.598 | 0.6 | 1.70055 / 30.11 | element 5 |
| 9 | 8.182 | 0.2 | air |  |
| 10 | 5.244 | 3.249 | 1.5251 / 56.38 | element 6, asphere |
| 11 | 6 | d11 | air | asphere |
| 12 | 21.195 | 2 | 1.48749 / 70.44 | element 7 |
| 13 | -16.672 | 1.086 | air |  |
| 14 | infinity | 3.4 | 1.5168 / 64.2 | plane plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.34E-04 | -5.5461E-06 | 2.7915E-08 |
| 2 | 0 | 2.6861E-04 | 2.504E-06 | 2.3353E-07 |
| 10 | 0 | -3.0306E-04 | -1.3415E-05 | -1.9911E-06 |
| 11 | 0 | 1.9342E-03 | 5.9893E-05 | -4.2081E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4 | mm | 0.0216 | printed | Example 15, table 15 in text.md |
| f_2 | focal length | position 2 | 8.4 | mm | 0.0336 | printed | Example 15, table 15 in text.md |
| f_3 | focal length | position 3 | 15.6 | mm | 0.0624 | printed | Example 15, table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 1 is printed as 34.564 without a minus sign. As printed the focal
  lengths would be 7.6 to 18.1; with -34.564 all three follow within 0.001 %.
- The heads of the aspheric lists name the surfaces "3rd (r1)", "12th (r2)", "15th (r10)" and "15th
  (r11)". The numbers in brackets are right, the others were left over from example 14: only with
  surfaces 1, 2, 10 and 11 do rays from the axis meet within 0.01 mm at all settings. The star in
  the table stands at r3, but belongs to r1 and r2.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0022 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
