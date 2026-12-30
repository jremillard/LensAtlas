# Projection lens with plastic aspheres, 53 degrees

- lens: US7310188B2/example-4
- source: US7310188B2
- example: Example 4, table 4 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a front projector, telecentric toward the display. Two of its lenses are plastic
with aspheric faces. By Fujinon Corporation, from the patent "Projection lens and projection type
display device using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives all lengths for a focal length of 1. They count as mm here.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use an entrance pupil of 0.4 mm
  for drawings.
- Half field: 26.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.271 | 0.1239 | 1.57135 / 53 | element 1 |
| 2 | 0.9877 | 0.1727 | air |  |
| 3 | 20.4039 | 0.1735 | 1.491 / 57.6 | element 2, asphere |
| 4 | 1.9497 | 0.7999 | air | asphere |
| 5 | 4.5264 | 0.3167 | 1.713 / 53.9 | element 3 |
| 6 | -1.9081 | 2.2517 | air |  |
| 7 | 12.1403 | 0.1425 | 1.491 / 57.6 | element 4, asphere |
| 8 | -6.21 | 0.0099 | air | asphere |
| 9 | 1.9305 | 0.2979 | 1.713 / 53.9 | element 5 |
| 10 | -1.1767 | 0.0501 | 1.68893 / 31.1 | cemented, element 6 |
| 11 | 1.2792 | 0.5284 | air |  |
| 12 | 2.6613 | 0.3341 | 1.62041 / 60.3 | element 7 |
| 13 | -1.7543 | 0.5404 | air |  |
| 14 | infinity | 1.2147 | 1.51633 / 64.1 |  |
| 15 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.8003E-01 | -1.2448E+00 | 1.4236E+00 | -8.8206E-01 | 0 |
| 4 | 0 | 8.1518E-01 | -1.2137E+00 | 1.0032E+00 | -7.3148E-01 | 0 |
| 7 | 0 | 5.2058E-01 | 2.4897E-01 | 4.964E-01 | -1.9342E+00 | 2.013E+00 |
| 8 | 0 | 6.0791E-01 | 3.8175E-01 | 4.9587E-01 | -1.2329E+00 | 8.2884E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.003 | printed | Example 4, table 4 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0 | mm | 0.012 | printed | Example 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1.0000 for a sphere (the K of this patent is 1 + K). The table here has the usual
  K, one less.
- The focus for a far object lies 0.0063 in front of the last surface. For a screen about 158 focal
  lengths away it lies on it, so the lens was calculated for a screen at such a distance.
- With a stop at surface 7 and a pupil of 0.32, beams over the whole field meet within 0.00100
  (rms).
- The table was read by an AI from the text of the patent and traced before it was taken.
