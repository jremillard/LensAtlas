# Compact zoom lens with the stop behind it, f = 1 to 1.41 mm (scaled)

- lens: US4294521A/example-1
- source: US4294521A
- example: Example 1, Table 1, FIG. 1
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.41073
- wavelength_um: 0.5876
- reading: AI

## Description

A two-group zoom lens for small 35 mm cameras. The negative front group and the positive rear group
move against each other, and the diaphragm is fixed behind the lens. All lengths are scaled to the
shortest focal length 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.026232 behind surface 16, as printed in the patent. This is for position 1; it is 0.202282
  at position 2.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d6 | bf |
|---|---|---|---|
| 1 | 1 | 0.650564 | 0.97235 |
| 2 | 1.41073 | 0.026232 | 1.1484 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.36654 | 0.041972 | 1.6481 / 33.8 |  |
| 2 | 1.576775 | 0.106333 | air |  |
| 3 | -6.201956 | 0.036725 | 1.51633 / 64.0 |  |
| 4 | 2.10043 | 0.084162 | air |  |
| 5 | 3.036415 | 0.081811 | 1.80518 / 25.5 |  |
| 6 | -7.125202 | d6 | air |  |
| 7 | 0.645669 | 0.097621 | 1.62041 / 60.3 |  |
| 8 | 2.247986 | 0.005246 | air |  |
| 9 | 0.558079 | 0.089936 | 1.62041 / 60.3 |  |
| 10 | 1.842916 | 0.005246 | air |  |
| 11 | 0.46429 | 0.059361 | 1.6968 / 55.6 |  |
| 12 | 0.689567 | 0.043619 | air |  |
| 13 | 22.459594 | 0.037903 | 1.80518 / 25.5 |  |
| 14 | 0.364344 | 0.052031 | air |  |
| 15 | -7.104266 | 0.041437 | 1.80518 / 25.5 |  |
| 16 | -0.967889 | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | below Table 1 |
| f_2 | focal length | position 2 | 1.41073 | mm | 0.00564 | printed | below Table 1 |
| bf_1 | back focal length | position 1 | 0.97235 | mm | 0.00389 | printed | below Table 1, l_W |
| bf_2 | back focal length | position 2 | 1.1484 | mm | 0.00459 | printed | below Table 1, l_T |
| front_f | focal length of surfaces 1 to 6 |  | -2.23279 | mm | 0.00893 | printed | below Table 1, F_A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 12 is printed as 1.689567. With 0.689567 both focal lengths and both back
  focal lengths follow to four digits; with the printed one the focal length is 0.585 instead of 1.
  Only this change of one digit fits.
- The focal length of the front group is printed as 2.23279 without its minus sign.
- The diaphragm lies 0.026232 (short end) to 0.202282 (long end) behind the last surface.
- For a 35 mm camera the patent multiplies all lengths by about 37 to 39 and gives F/3.8.
- The table was read by an AI from the text of the patent and traced before it was taken.
