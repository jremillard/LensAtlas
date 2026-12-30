# Wide projection lens with intermediate picture

- lens: US12684097B2/example-8
- source: US12684097B2
- example: Example 8, tables 29A to 31 in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -4.96
- f_number: 1.6
- half_field_deg: 66.2
- wavelength_um: 0.5876
- reading: AI

## Description

Wide projection lens that forms an intermediate picture inside. The screen is on the side of surface
1, the display behind the last surface. By FUJIFILM Corporation, from the patent "Image forming
optical system, projection type display device, and imaging apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.5866 | 3.499 | 1.53158 / 55.08 | element 1, asphere |
| 2 | -24.2661 | 9.5616 | air | asphere |
| 3 | 63.4433 | 1.7003 | 1.8042 / 46.5 | element 2 |
| 4 | 20.4061 | 7.3956 | air |  |
| 5 | 96.6959 | 1.2003 | 1.8042 / 46.5 | element 3 |
| 6 | 16.9432 | 18.5218 | air |  |
| 7 | -26.0435 | 10.7823 | 1.58913 / 61.13 | element 4 |
| 8 | -50.7306 | 2.2391 | air |  |
| 9 | 139.7282 | 8.5672 | 1.48749 / 70.44 | element 5 |
| 10 | -33.9915 | 11.885 | air |  |
| 11 | 50.4244 | 2.6337 | 1.71736 / 29.52 | element 6 |
| 12 | 152.6116 | 41.5009 | air |  |
| 13 | 48.6419 | 12.3541 | 1.58913 / 61.25 | element 7 |
| 14 | -28.9712 | 1.32 | 1.84667 / 23.79 | cemented, element 8 |
| 15 | infinity | 1.1566 | air |  |
| 16 | 116.2197 | 1.4 | 1.84667 / 23.79 | element 9 |
| 17 | 30.4357 | 14.7154 | 1.497 / 81.61 | cemented, element 10 |
| 18 | -42.1254 | 0.7584 | air |  |
| 19 | -47.5687 | 4.2813 | 1.51007 / 56.24 | element 11, asphere |
| 20 | -28.6725 | 55.8683 | air | asphere |
| 21 | 112.1696 | 7.9514 | 1.80518 / 25.46 | element 12 |
| 22 | -112.1696 | 44.9307 | air |  |
| 23 | -28.5698 | 3.8037 | 1.51007 / 56.24 | element 13, asphere |
| 24 | -27.1054 | 19.7283 | air | asphere |
| 25 | 127.928 | 6.8025 | 1.7725 / 49.6 | element 14 |
| 26 | -25.9831 | 1.12 | 1.80518 / 25.46 | cemented, element 15 |
| 27 | -52.1136 | 12.2331 | air |  |
| 28 | infinity | 3.3532 | air | stop |
| 29 | -22.6459 | 1.0119 | 1.80518 / 25.46 | element 16 |
| 30 | 51.5901 | 0.3488 | air |  |
| 31 | 77.2783 | 4.5422 | 1.53172 / 48.84 | element 17 |
| 32 | -32.7095 | 11.9033 | air |  |
| 33 | -281.9466 | 9.0196 | 1.48749 / 70.44 | element 18 |
| 34 | -27.3764 | 1.3994 | air |  |
| 35 | 40.0006 | 4.8565 | 1.80518 / 25.46 | element 19 |
| 36 | 11227.2406 | 0.5693 | air |  |
| 37 | -345.0975 | 1.1367 | 1.8044 / 39.58 | element 20 |
| 38 | 12596.3176 | 16.7007 | air |  |
| 39 | infinity | 26.9 | 1.5168 / 64.2 | element 21 |
| 40 | infinity | 0.0375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.4147464 | 1.7777123E-03 | 3.4490917E-05 | -5.7611777E-06 | 7.4469629E-08 | 6.9449899E-09 | -1.8788527E-10 | -4.7343381E-12 | 2.1007545E-13 | 1.180651E-15 | -1.2612907E-16 | 4.0913794E-19 | 4.2466115E-20 | -3.6926214E-22 | -7.2924829E-24 | 9.9248707E-26 | 3.6258054E-28 | -9.7954146E-30 | 3.5143489E-32 |
| 2 | -4.7456972 | 2.2970637E-03 | -2.1589344E-04 | 2.5069755E-05 | -1.9149384E-06 | 7.5922331E-08 | -1.0050961E-09 | -3.5690958E-11 | 1.9192048E-12 | -4.3775005E-14 | 5.0812505E-16 | 1.1536497E-17 | -5.7556132E-19 | -7.6932714E-21 | 1.0326221E-21 | -2.913766E-23 | 3.8904933E-25 | -2.4240685E-27 | 4.8205067E-30 |
| 19 | -4.6768238 | 0 | 1.4529358E-05 | -1.7067007E-06 | 3.3371827E-07 | -7.863884E-08 | 5.7489108E-09 | 3.0904551E-10 | -6.6839017E-11 | 1.8485907E-12 | 2.2650344E-13 | -1.4655056E-14 | -2.1927976E-16 | 3.751369E-17 | -3.4506329E-19 | -4.301249E-20 | 8.7489505E-22 | 1.87928E-23 | -5.0716397E-25 |
| 20 | -0.16643871 | 6.6844047E-20 | 3.9572407E-05 | -2.7759897E-06 | 2.6229316E-07 | -9.1085322E-09 | -2.747125E-09 | 2.6181497E-10 | 5.9358552E-12 | -1.4425797E-12 | 1.4159813E-14 | 3.8853705E-15 | -9.1923691E-17 | -5.7396637E-18 | 1.8320345E-19 | 4.4636184E-21 | -1.6948724E-22 | -1.4300797E-24 | 6.1646451E-26 |
| 23 | 0.3387039 | -1.0534808E-19 | 1.7130621E-06 | 9.9002376E-07 | -2.6304305E-08 | -1.3124718E-08 | 1.9021557E-09 | -3.894933E-12 | -1.2130022E-11 | 2.9253005E-13 | 3.8895228E-14 | -1.0531538E-15 | -8.0150813E-17 | 1.6620655E-18 | 1.1172026E-19 | -1.2481771E-21 | -9.5365218E-23 | 3.6105081E-25 | 3.6418672E-26 |
| 24 | -0.13885279 | 0 | -1.0359266E-06 | 1.7637691E-06 | -1.0057597E-08 | -4.4981235E-08 | 5.6080916E-09 | 3.4140701E-11 | -4.6226213E-11 | 1.9385332E-12 | 1.348193E-13 | -1.088232E-14 | -8.5962232E-17 | 2.5042193E-17 | -3.1938916E-19 | -2.6734491E-20 | 6.3939451E-22 | 1.0847508E-23 | -3.451208E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | -4.96 | mm | 0.015 | printed | Example 8, tables 29A to 31 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.0375 | mm | 0.07 | printed | Example 8, tables 29A to 31 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
