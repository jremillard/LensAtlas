# Zoom lens, 12 elements, 36.2 to 101.3 mm, f/4.7 to 6.8

- lens: US5592334A/example-3
- source: US5592334A
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.3
- f_number: 4.7 to 6.8
- half_field_deg: 30.8 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
1 aspheric surface. The focal length is 36.2 to 101.3 mm at f/4.7 to 6.8, with a half field of 30.8
to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d17 | d23 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.7 | 30.8 | 5.2 | 14.96 | 7.075 |
| 2 | 60.5 | 5.6 | 19.6 | 13.556 | 7.086 | 24.681 |
| 3 | 101.3 | 6.8 | 12 | 21.22 | 1.2 | 50.868 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.58 | 1.834 / 37.16 | element 1 |
| 2 | 23.49 | 4.5 | 1.53172 / 48.9 | element 2 |
| 3 | -319.998 | 0.2 | air |  |
| 4 | 25.975 | 4.4 | 1.51112 / 60.48 | element 3 |
| 5 | -109.465 | d5 | air |  |
| 6 | infinity | 1.2 | air | stop |
| 7 | -20.917 | 1.1 | 1.72916 / 54.68 | element 4 |
| 8 | 46.812 | 0.86 | air |  |
| 9 | -36.341 | 1.04 | 1.72916 / 54.68 | element 5 |
| 10 | 67.592 | 0.23 | air |  |
| 11 | 28.827 | 3 | 1.78472 / 25.68 | element 6 |
| 12 | -24.287 | 1.65 | air |  |
| 13 | 40.494 | 3.2 | 1.56384 / 60.69 | element 7 |
| 14 | -22.226 | 0.83 | air | asphere |
| 15 | -16.009 | 1.2 | 1.80518 / 25.43 | element 8 |
| 16 | 30.462 | 5.88 | 1.6968 / 56.49 | element 9 |
| 17 | -14.544 | d17 | air |  |
| 18 | -57.572 | 3.38 | 1.78472 / 25.68 | element 10 |
| 19 | -23.528 | 0.4 | air |  |
| 20 | -34.802 | 1.6 | 1.7725 / 49.66 | element 11 |
| 21 | -711.317 | 4.8 | air |  |
| 22 | -18.184 | 2 | 1.7725 / 49.66 | element 12 |
| 23 | -127.282 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 8.2474E-05 | 2.9562E-07 | 4.6595E-10 | 1.9196E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.075 | mm | 0.2172 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 24.681 | mm | 0.363 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.868 | mm | 0.6078 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term A10 of surface 14 is printed 0.49196 x 10^-10 and taken as 0.19196 x
  10^-10. With it the light at 0.7 of the picture height meets within 0.07 mm, with the printed
  value it is spread over 0.3 to 0.4 mm. No other change of one number does that, but the printed
  page was not seen.
- The label r_22 is printed twice; the second one is taken as r_23.
- The table was read by an AI from the text of the patent and traced before it was taken.
