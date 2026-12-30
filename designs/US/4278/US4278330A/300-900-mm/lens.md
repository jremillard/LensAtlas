# Mirror telephoto zoom lens, 300 to 900 mm, 7 lenses behind one mirror

- lens: US4278330A/300-900-mm
- source: US4278330A
- example: Table for 300 to 900 mm, in the claims of text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere, conic, mirror
- materials: model glass
- configurations: 13
- object: infinity
- focal_length_mm: 300 to 900
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom system for observing far things, by Applied Systems Corporation. One big parabolic mirror
collects the light. Seven small lenses behind it carry its picture on, and two moving groups change
the focal length. The zoom works with a virtual picture: the first lens stands in front of the focus
of the mirror. From the patent "Catadioptric virtual-zoom optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 100 mm
  for drawings.
- Field: not given in the text.
- Image: surface 15, plane.

| position | d2 | d4 | d9 | d14 |
|---|---|---|---|---|
| 1 | -7.534 | -57.62 | -7.468 | -69.982 |
| 2 | -20.531 | -44.623 | -13.033 | -64.395 |
| 3 | -29.824 | -35.33 | -18.022 | -59.34 |
| 4 | -36.664 | -28.49 | -22.561 | -54.728 |
| 5 | -41.82 | -23.334 | -26.736 | -50.488 |
| 6 | -45.783 | -19.37 | -30.608 | -46.558 |
| 7 | -48.882 | -16.272 | -34.226 | -42.888 |
| 8 | -51.338 | -13.815 | -37.627 | -39.442 |
| 9 | -53.31 | -11.844 | -40.842 | -36.183 |
| 10 | -54.908 | -10.246 | -43.894 | -33.09 |
| 11 | -56.215 | -8.939 | -46.803 | -30.14 |
| 12 | -57.291 | -7.863 | -49.586 | -27.317 |
| 13 | -58.154 | -7 | -52.492 | -24.655 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -1041.4 | -335 | mirror | parabolic main mirror |
| 2 | sphere | infinity | d2 | air | stop |
| 3 | sphere | 1122.04 | -5.08 | 1.6203 / 60.32 |  |
| 4 | sphere | -111.11 | d4 | air |  |
| 5 | sphere | 198.69 | -7.62 | 1.7550 / 27.57 |  |
| 6 | sphere | 82.29 | -5.08 | 1.6203 / 60.32 |  |
| 7 | sphere | 166.79 | -203.2 | air |  |
| 8 | sphere | -416.23 | -5.08 | 1.7550 / 27.57 |  |
| 9 | sphere | -93.46 | d9 | air |  |
| 10 | sphere | -380 | -10.16 | 1.6203 / 60.32 |  |
| 11 | sphere | 146.62 | -0.508 | air |  |
| 12 | sphere | -60.17 | -17.78 | 1.6203 / 60.32 |  |
| 13 | sphere | 82.29 | -5.08 | 1.7550 / 27.57 |  |
| 14 | sphere | 380 | d14 | air |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 300 | mm | 2.4 | printed | table |
| f_2 | focal length | position 2 | 350 | mm | 2.8 | printed | table |
| f_3 | focal length | position 3 | 400 | mm | 3.2 | printed | table |
| f_4 | focal length | position 4 | 450 | mm | 3.6 | printed | table |
| f_5 | focal length | position 5 | 500 | mm | 4 | printed | table |
| f_6 | focal length | position 6 | 550 | mm | 4.4 | printed | table |
| f_7 | focal length | position 7 | 600 | mm | 4.8 | printed | table |
| f_8 | focal length | position 8 | 650 | mm | 5.2 | printed | table |
| f_9 | focal length | position 9 | 700 | mm | 5.6 | printed | table |
| f_10 | focal length | position 10 | 750 | mm | 6 | printed | table |
| f_11 | focal length | position 11 | 800 | mm | 6.4 | printed | table |
| f_12 | focal length | position 12 | 850 | mm | 6.8 | printed | table |
| f_13 | focal length | position 13 | 900 | mm | 7.2 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is not printed. It is calculated for each position. The length from the stop to
  the picture stays the same within 0.3 mm over the whole zoom range, as it must.
- The patent prints R13 = 380.00. With this the focal lengths are up to 38 % wrong and the length
  changes by 24 mm. With -380.00 all 13 focal lengths agree to 0.2 % and the length stays the same.
- The patent lists the lenses in the direction of the light. Behind the mirror the light runs to the
  left, so radii and distances have the other sign here. The mirror that turns the light out to the
  side is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
