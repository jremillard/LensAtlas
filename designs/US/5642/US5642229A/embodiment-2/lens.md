# Projection lens for a television tube, 140.5 mm

- lens: US5642229A/embodiment-2
- source: US5642229A
- example: Embodiment 2 (Tables 4 and 5), in text.md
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

- Object at a distance of 2849.542 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.348 | 7.623 | 1.4920 / 55.4 | asphere |
| 2 | 182.339 | 27.949 | air | asphere |
| 3 | -345.322 | 10 | 1.5168 / 64.2 |  |
| 4 | -655.715 | 26.093 | air |  |
| 5 | 102.85 | 26 | 1.5891 / 61.3 |  |
| 6 | 2025.335 | 1.375 | air |  |
| 7 | 477.827 | 15.644 | 1.5168 / 64.2 |  |
| 8 | -520.634 | 20.422 | air |  |
| 9 | -273.105 | 8.251 | 1.4920 / 55.4 | asphere |
| 10 | -194.406 | 30.667 | air | asphere |
| 11 | 199.693 | 8.317 | 1.4920 / 55.4 | asphere |
| 12 | 402.35 | 20.617 | air | asphere |
| 13 | -64.654 | 4 | 1.5168 / 64.2 |  |
| 14 | -95 | 7 | air |  |
| 15 | -95 | 3.5 | 1.6200 / 36.3 |  |
| 16 | infinity | 15 | 1.3997 | cooling liquid |
| 17 | infinity | 7 | 1.5374 | glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.276728 | -6.57396E-08 | 1.81305E-11 | -2.05549E-15 | -1.91032E-20 |
| 2 | -0.747567 | 3.76382E-08 | 3.02222E-11 | -2.66849E-15 | 1.90541E-19 |
| 9 | 15.500683 | -9.61652E-07 | 3.53007E-11 | -2.04995E-15 | 3.22321E-18 |
| 10 | 6.609232 | -1.02535E-06 | 1.38731E-10 | -1.65659E-14 | 3.33257E-18 |
| 11 | -7.265274 | -1.57793E-06 | -3.39863E-10 | 8.96738E-14 | -3.4237E-17 |
| 12 | -12.370288 | -1.31854E-06 | -4.23951E-10 | 1.05263E-13 | -2.51929E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 7 | mm | 1.5 | printed | last distance of the table |
| p1_over_p0 | power of the first lens divided by the power of the whole lens | paraxial | 0.146 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the share of the first lens of 0.099 for embodiment 2 and 0.146 for embodiment
  3. The tables give them the other way round, so the two sentences have changed places.
- Focal length: not printed. The table gives 140.5 mm.
- The paraxial image lies about 1 mm behind the end of the table, in all embodiments. The index is
  for yellow light, while the tubes are used with green light near 545 nm, which is focused earlier.
  The tolerance allows for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
