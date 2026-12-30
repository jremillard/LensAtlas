# Mirror telephoto zoom lens, 900 to 4100 mm, 7 lenses behind one mirror

- lens: US4278330A/900-4100-mm
- source: US4278330A
- example: Table for 900 to 4100 mm, in the claims of text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere, conic, mirror
- materials: model glass
- configurations: 12
- object: infinity
- focal_length_mm: 900 to 4100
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
- Entrance pupil diameter 400.
- Field: image heights up to 9.
- Image: surface 15, plane.

| position | d2 | d4 | d9 | d14 |
|---|---|---|---|---|
| 1 | -8.834 | -62.615 | -8.63 | -114.633 |
| 2 | -23.435 | -48.014 | -24.046 | -99.238 |
| 3 | -31.172 | -40.277 | -36.525 | -86.678 |
| 4 | -35.757 | -35.692 | -47.291 | -75.823 |
| 5 | -38.671 | -32.778 | -56.902 | -66.145 |
| 6 | -40.613 | -30.836 | -65.677 | -57.338 |
| 7 | -41.95 | -29.499 | -73.818 | -49.211 |
| 8 | -42.889 | -28.56 | -81.458 | -41.651 |
| 9 | -43.559 | -27.89 | -88.692 | -34.548 |
| 10 | -44.039 | -27.41 | -95.588 | -27.846 |
| 11 | -44.382 | -27.067 | -102.197 | -21.494 |
| 12 | -44.598 | -26.851 | -106.6 | -16.731 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -2000 | -785.622 | mirror | parabolic main mirror |
| 2 | sphere | infinity | d2 | air | stop |
| 3 | sphere | infinity | -6.35 | 1.4339 / 95.14 |  |
| 4 | sphere | -115.75 | d4 | air |  |
| 5 | sphere | 453.68 | -11.43 | 1.6540 / 39.62 |  |
| 6 | sphere | 119.83 | -6.35 | 1.4339 / 95.14 |  |
| 7 | sphere | -340.45 | -508 | air |  |
| 8 | sphere | -354.7 | -6.35 | 1.7550 / 27.57 |  |
| 9 | sphere | -141 | d9 | air |  |
| 10 | sphere | -1589.8 | -10.16 | 1.6203 / 60.32 |  |
| 11 | sphere | 191.67 | -0.508 | air |  |
| 12 | sphere | -85.05 | -17.78 | 1.6203 / 60.32 |  |
| 13 | sphere | 167.55 | -6.35 | 1.7550 / 27.57 |  |
| 14 | sphere | infinity | d14 | air |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 900 | mm | 7.2 | printed | table |
| f_2 | focal length | position 2 | 1200 | mm | 9.6 | printed | table |
| f_3 | focal length | position 3 | 1500 | mm | 12 | printed | table |
| f_4 | focal length | position 4 | 1800 | mm | 14.4 | printed | table |
| f_5 | focal length | position 5 | 2100 | mm | 16.8 | printed | table |
| f_6 | focal length | position 6 | 2400 | mm | 19.2 | printed | table |
| f_7 | focal length | position 7 | 2700 | mm | 21.6 | printed | table |
| f_8 | focal length | position 8 | 3000 | mm | 24 | printed | table |
| f_9 | focal length | position 9 | 3300 | mm | 26.4 | printed | table |
| f_10 | focal length | position 10 | 3600 | mm | 28.8 | printed | table |
| f_11 | focal length | position 11 | 3900 | mm | 31.2 | printed | table |
| f_12 | focal length | position 12 | 4100 | mm | 32.8 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is not printed. It is calculated for each position. The length from the stop to
  the picture stays the same within 0.3 mm over the whole zoom range, as it must.
- The patent prints S5 = 105.600 for 4100 mm. The table gives 4070 mm with it, and the length
  changes by 0.9 mm. With 106.600 the focal length is 4098 mm and the length fits. So one digit is a
  misprint.
- The patent prints R1 = 2000.00 here and -2000.00 in the other claims. It is a hollow mirror.
- The patent lists the lenses in the direction of the light. Behind the mirror the light runs to the
  left, so radii and distances have the other sign here. The mirror that turns the light out to the
  side is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
