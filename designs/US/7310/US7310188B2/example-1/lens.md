# Projection lens with plastic aspheres, 53 degrees

- lens: US7310188B2/example-1
- source: US7310188B2
- example: Example 1, table 1 in text.md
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
- Half field: 26.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.8936 | 0.0747 | 1.56883 / 56.4 | element 1 |
| 2 | 1.1095 | 0.2262 | air |  |
| 3 | -3.9371 | 0.1744 | 1.491 / 57.6 | element 2, asphere |
| 4 | 3.4053 | 0.7406 | air | asphere |
| 5 | 5.7561 | 0.3817 | 1.713 / 53.9 | element 3 |
| 6 | -1.8391 | 2.1653 | air |  |
| 7 | -2.8579 | 0.2787 | 1.491 / 57.6 | element 4, asphere |
| 8 | -1.1895 | 0.01 | air | asphere |
| 9 | 2.2877 | 0.3362 | 1.62041 / 60.3 | element 5 |
| 10 | -1.1808 | 0.0548 | 1.64769 / 33.8 | cemented, element 6 |
| 11 | 1.1808 | 0.4295 | air |  |
| 12 | 2.0224 | 0.3604 | 1.58913 / 61.1 | element 7 |
| 13 | -2.0224 | 0.578 | air |  |
| 14 | infinity | 1.2208 | 1.51633 / 64.1 |  |
| 15 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.3304E+00 | -6.5956E-01 | -1.9036E+00 | 1.5967E+00 | 2.2048E+00 | -1.7693E+00 | -4.0166E+00 | 3.7778E+00 | 1.7758E-01 |
| 4 | 0 | 1.2935E+00 | -9.0188E-01 | -8.989E-01 | 1.1773E+00 | 8.2699E-01 | -3.3632E+00 | 2.3424E-01 | 3.9352E+00 | -1.7857E+00 |
| 7 | 0 | -2.2875E-01 | 3.1223E-01 | -1.2193E+00 | 3.9879E-01 | 1.0629E+00 | 5.4542E+00 | -2.984E+01 | 4.9896E+01 | -3.3882E+01 |
| 8 | 0 | -8.2131E-02 | 3.9199E-02 | 5.7905E-01 | -3.8238E+00 | 4.6682E+00 | 2.6432E+00 | -7.0428E+00 | -1.3358E+00 | 2.7981E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.003 | printed | Example 1, table 1 in text.md |
| image | distance of the focus from the last surface | object at infinity | 0 | mm | 0.012 | printed | Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is printed as 1.0000 for a sphere (the K of this patent is 1 + K). The table here has the usual
  K, one less.
- The focus for a far object lies 0.0095 in front of the last surface. For a screen about 105 focal
  lengths away it lies on it, so the lens was calculated for a screen at such a distance.
- With a stop at surface 7 and a pupil of 0.32, beams over the whole field meet within 0.00026
  (rms).
- The table was read by an AI from the text of the patent and traced before it was taken.
