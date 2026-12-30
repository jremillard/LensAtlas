# Anamorphic projection lens, wide pictures from a narrower display, example 5

- lens: US8801197B2/example-5
- source: US8801197B2
- example: Tables 7 and 8 in text.md
- type: anamorphic projection lens
- elements: 24
- surfaces: sphere, even asphere, cylinder, toroid
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens that stretches the picture sideways: a front group, a group of cylinder lenses that
act up and down only, and a rear group. One lens of the group acts sideways only and is aspheric. By
Seiko Epson Corporation, from the patent "Projection optical system and projector including the
same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Surfaces 36 and 37: the curve and its aspheric terms belong to x only (use x in place of r); they
  are straight in y.

## System

- Object at a distance of 2994.89 from surface 1.
- Stop: not given in the text. Use surface 22. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -96.790194 | 5.23 | 1.497 / 81.5448 | element 1, asphere |
| 2 | even asphere | -83.307161 | 0.1 | air | asphere |
| 3 | sphere | 218.66579 | 4.06228 | 1.53769 / 72.5731 | element 2 |
| 4 | sphere | 29.951037 | 17.6748 | air |  |
| 5 | sphere | -48.710095 | 1.80466 | 1.61716 / 61.8658 | element 3 |
| 6 | sphere | 48.163061 | 7.76326 | 1.78398 / 25.9224 | cemented, element 4 |
| 7 | sphere | -626.06931 | 11.267 | air |  |
| 8 | sphere | -37.032178 | 2.29374 | 1.82092 / 24.5527 | element 5 |
| 9 | sphere | 1036.3269 | 13.6472 | 1.52549 / 61.9501 | cemented, element 6 |
| 10 | sphere | -43.12053 | 0.598592 | air |  |
| 11 | even asphere | -275.00363 | 4 | 1.61479 / 38.3363 | element 7, asphere |
| 12 | even asphere | -216.74051 | 15.8843 | air | asphere |
| 13 | sphere | -5044.6242 | 8.08798 | 1.71475 / 29.2045 | element 8 |
| 14 | sphere | -86.241502 | 0.1 | air |  |
| 15 | sphere | 83.540521 | 6.94749 | 1.71357 / 29.2753 | element 9 |
| 16 | sphere | 133.5318 | 60.2792 | air |  |
| 17 | sphere | 65.163269 | 2.2 | 1.83811 / 34.8844 | element 10 |
| 18 | sphere | 44.73007 | 15.6857 | 1.49709 / 81.4574 | cemented, element 11 |
| 19 | sphere | -195.94577 | 0.679457 | air |  |
| 20 | sphere | -77.535527 | 1.4 | 1.77881 / 46.6191 | element 12 |
| 21 | sphere | 119.58034 | 24.1866 | air |  |
| 22 | sphere | 97.702446 | 4.73043 | 1.5695 / 46.6259 | element 13 |
| 23 | sphere | -48.376544 | 1.1624 | air |  |
| 24 | sphere | -84.02826 | 1.4 | 1.79592 / 45.2919 | element 14 |
| 25 | sphere | 43.528662 | 0.1 | air |  |
| 26 | sphere | 40.889724 | 7.58313 | 1.50642 / 73.4983 | element 15 |
| 27 | sphere | -26.493772 | 1.4 | 1.76061 / 48.1918 | cemented, element 16 |
| 28 | sphere | -50.780015 | 2.1 | air |  |
| 29 | cylinder | y: 56.867589, x: infinity | 4.99599 | 1.78026 / 46.5021 | element 17 |
| 30 | cylinder | y: -63.99442, x: infinity | 6.57962 | 1.68041 / 31.5912 | cemented, element 18 |
| 31 | cylinder | y: 35.11289, x: infinity | 7.03509 | air |  |
| 32 | cylinder | y: 39.731254, x: infinity | 3.5 | 1.84666 / 23.7775 | element 19 |
| 33 | cylinder | y: 89.163025, x: infinity | 12.2838 | air |  |
| 34 | cylinder | y: -142.11751, x: infinity | 2 | 1.497 / 81.5448 | element 20 |
| 35 | cylinder | y: 50.382994, x: infinity | 7 | air |  |
| 36 | toroid | y: infinity, x: -128.13416 | 3 | 1.84666 / 23.7775 | element 21, asphere |
| 37 | toroid | y: infinity, x: -131.25832 | 7.1131 | air | asphere |
| 38 | sphere | -26.544137 | 2.16316 | 1.72569 / 34.764 | element 22 |
| 39 | sphere | -48.13901 | 3.31644 | air |  |
| 40 | even asphere | -59.21149 | 5 | 1.60632 / 40.6828 | element 23, asphere |
| 41 | even asphere | -35.285063 | 1.73747 | air | asphere |
| 42 | sphere | 137.19112 | 8.90721 | 1.51053 / 78.0491 | element 24 |
| 43 | sphere | -41.412637 | 37.07 | air |  |
| 44 | sphere | infinity | 40.93 | 1.51633 / 64.1411 |  |
| 45 | sphere | infinity | 2 | air |  |
| 46 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.70476 | -1E-06 | 4.43E-09 | -3.83E-12 | 1.31E-15 | -1.42E-19 | 0 |
| 2 | -14.9638 | -6E-06 | 1.1E-08 | -1.04E-11 | 5.32E-15 | -1.42E-18 | 1.64E-22 |
| 11 | -27.2053 | -2E-06 | -6.76E-10 | 7.56E-12 | -1.01E-14 | 6.28E-18 | -1.54E-21 |
| 12 | 10.7121 | -1E-06 | -7.1E-10 | 6.02E-12 | -7.55E-15 | 4.46E-18 | -1.04E-21 |
| 36 | 0 | -1.559533995636E-06 | 2.9682688746E-09 | -1.986369922744E-11 | 7.997467301995E-14 | 0 | 0 |
| 37 | 0 | -1.418236397159E-06 | 1.938009758369E-09 | -1.214626312277E-11 | 5.412119972669E-14 | 0 | 0 |
| 40 | -5.62209 | -4E-06 | 1.36E-09 | 4.46E-11 | -8.57E-15 | 0 | 0 |
| 41 | -3.14909 | -7E-06 | 6.48E-09 | 1.75E-11 | 3.29E-14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the image from the last surface | object at the printed distance | 2 | mm | 0.06 | printed | Tables 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Directions: y is up and down (radius R1 of the patent), x is sideways (R2). The lens table, the
  focal length and the expected values here are for y. By calculation the focal length is 28.9 mm in
  y and 21.6 mm in x, and the picture is enlarged 105 times in y and 141 times in x.
- The table prints A4 with one digit only (-0.000001 for example), which blurs the picture by 0.05
  to 0.1 mm at the edge of the display. With A4 changed inside this rounding the spots become nearly
  sharp (0.003 to 0.017 mm).
- Misprint corrected: the radius of surface 29 is 56.867589. The table prints 58.867589; with it the
  picture for y lies 3.6 mm behind the picture for x. Changed by this one digit both agree (1.94 and
  1.98, printed 2). The sister examples have 56.6 to 57.5.
- Misprint corrected: A6 of surface 36 is +2.96826887459989E-009. The table prints a minus sign;
  with it the picture is blurred 0.1 mm on the axis, without it 0.007 mm.
- By calculation, light that leaves the display straight crosses the axis near surface 22, so the
  stop belongs there.
- The table was read by an AI from the text of the patent and traced before it was taken.
