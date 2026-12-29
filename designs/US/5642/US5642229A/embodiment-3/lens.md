# Projection lens for a television tube, 140.4 mm

- lens: US5642229A/embodiment-3
- source: US5642229A
- example: Embodiment 3 (Tables 6 and 7), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by Mitsubishi Electric, from the patent "Projection lens unit". It
throws the picture of a bright one-color tube on a large screen. It has eight lenses in three
groups, two of them negative lenses at the tube. Their distance is changed for other screen sizes.
The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2842 from surface 1.
- Stop: not given in the text. Use surface 2. No expected value depends on it.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.505 | 8.471 | 1.4920 / 55.4 | asphere |
| 2 | 180.555 | 28.827 | air | asphere |
| 3 | -215.094 | 4.168 | 1.5168 / 64.2 |  |
| 4 | -299.074 | 28.636 | air |  |
| 5 | 102.154 | 35.356 | 1.5891 / 61.3 |  |
| 6 | -1015.77 | 0.1 | air |  |
| 7 | 455.119 | 14.388 | 1.5168 / 64.2 |  |
| 8 | -3559.558 | 18.832 | air |  |
| 9 | -327.532 | 11.771 | 1.4920 / 55.4 | asphere |
| 10 | -231.428 | 27.247 | air | asphere |
| 11 | 184.629 | 11.859 | 1.4920 / 55.4 | asphere |
| 12 | 348.651 | 20.845 | air | asphere |
| 13 | -68.268 | 4 | 1.5168 / 64.2 |  |
| 14 | -95 | 7 | air |  |
| 15 | -95 | 3.5 | 1.6200 / 36.3 |  |
| 16 | infinity | 15 | 1.3997 | cooling liquid |
| 17 | infinity | 7 | 1.5374 | glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.213016 | -6.41063E-08 | 1.53266E-11 | -1.60825E-15 | -5.43699E-20 |
| 2 | -0.8361 | 3.52582E-08 | 2.38226E-11 | -1.44051E-15 | 1.03066E-20 |
| 9 | 24.450671 | -8.19025E-07 | 2.86889E-11 | -3.15062E-15 | 3.39824E-18 |
| 10 | 10.829816 | -9.59246E-07 | 1.41235E-10 | -1.48134E-14 | 3.09364E-18 |
| 11 | -3.207069 | -1.31928E-06 | -2.73353E-10 | 6.29674E-14 | -2.7791E-17 |
| 12 | 30 | -9.89156E-07 | -3.70784E-10 | 6.84706E-14 | -1.41281E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 7 | mm | 1.5 | printed | last distance of the table |
| p1_over_p0 | power of the first lens divided by the power of the whole lens | paraxial | 0.099 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 5: the patent prints 108.154. With it the image lies 13 mm behind the tube face and the
  light on the axis does not meet. With 102.154 both are right, and the first lens has the printed
  share of 0.099 of the whole power. So 102.154 is used here.
- The patent prints the share of the first lens of 0.099 for embodiment 2 and 0.146 for embodiment
  3. The tables give them the other way round, so the two sentences have changed places.
- Focal length: not printed. The table gives 140.4 mm.
- The paraxial image lies about 1 mm behind the end of the table, in all embodiments. The index is
  for yellow light, while the tubes are used with green light near 545 nm, which is focused earlier.
  The tolerance allows for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
