# Projection lens for a television tube, 140.3 mm

- lens: US5642229A/embodiment-1
- source: US5642229A
- example: Embodiment 1 (Tables 1 and 2), in text.md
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

- Object at a distance of 2845.38 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.988 | 7.31 | 1.4920 / 55.4 | asphere |
| 2 | 201.352 | 23.828 | air | asphere |
| 3 | -417.76 | 10 | 1.5168 / 64.2 |  |
| 4 | -1018.771 | 30.322 | air |  |
| 5 | 101.112 | 27 | 1.5891 / 61.3 |  |
| 6 | -31010.981 | 0.5 | air |  |
| 7 | 627.908 | 19.635 | 1.5168 / 64.2 |  |
| 8 | -574.696 | 16.554 | air |  |
| 9 | -330.073 | 10.5 | 1.4920 / 55.4 | asphere |
| 10 | -232.077 | 30.929 | air | asphere |
| 11 | 207.706 | 10.418 | 1.4920 / 55.4 | asphere |
| 12 | 468.797 | 20.124 | air | asphere |
| 13 | -65.227 | 4 | 1.5168 / 64.2 |  |
| 14 | -95 | 7 | air |  |
| 15 | -95 | 3.5 | 1.6200 / 36.3 |  |
| 16 | infinity | 15 | 1.3997 | cooling liquid |
| 17 | infinity | 7 | 1.5374 | glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.349258 | -7.32615E-08 | 1.60089E-11 | -1.24397E-15 | -4.47168E-20 |
| 2 | -1.355255 | 2.79429E-08 | 2.6756E-11 | -1.69829E-15 | 9.86783E-20 |
| 9 | 24.254848 | -8.44382E-07 | 4.04277E-11 | -3.6233E-15 | 3.07655E-18 |
| 10 | 10.616728 | -9.45487E-07 | 1.39651E-10 | -1.49841E-14 | 2.98915E-18 |
| 11 | -10.469533 | -1.45079E-06 | -3.15598E-10 | 6.61905E-14 | -2.38885E-17 |
| 12 | 2.861217 | -1.20053E-06 | -3.92958E-10 | 8.61659E-14 | -1.68525E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 7 | mm | 1.5 | printed | last distance of the table |
| p1_over_p0 | power of the first lens divided by the power of the whole lens | paraxial | 0.135 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints the power of the last lens divided by that of the lens before it, 1.971. It
  comes out when the last lens is taken with the liquid.
- Focal length: not printed. The table gives 140.3 mm.
- The paraxial image lies about 1 mm behind the end of the table, in all embodiments. The index is
  for yellow light, while the tubes are used with green light near 545 nm, which is focused earlier.
  The tolerance allows for that.
- Table 3 has the distances for screens of 70 and 300 inches too. Only the table for 100 inches is
  used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
