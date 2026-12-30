# Anamorphic projection lens, wide pictures from a narrower display, comparative example

- lens: US8801197B2/comparative-example
- source: US8801197B2
- example: Table 6 in text.md
- type: anamorphic projection lens
- elements: 23
- surfaces: sphere, even asphere, cylinder
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens that stretches the picture sideways: a front group, a group of cylinder lenses that
act up and down only, and a rear group. Without the sideways lens, for comparison. By Seiko Epson
Corporation, from the patent "Projection optical system and projector including the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2990.49 from surface 1.
- Stop: not given in the text. Use surface 22. No expected value depends on it.
- F-number 3.5 (up and down; 2.6 sideways).
- Field: image heights up to 10.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -104.82863 | 5.23 | 1.497 / 81.5448 | element 1, asphere |
| 2 | even asphere | -92.432382 | 0.1 | air | asphere |
| 3 | sphere | 162.96251 | 4.06228 | 1.53683 / 72.7291 | element 2 |
| 4 | sphere | 28.814703 | 18.1725 | air |  |
| 5 | sphere | -47.37109 | 1.80466 | 1.6228 / 61.3121 | element 3 |
| 6 | sphere | 49.460292 | 7.63975 | 1.78181 / 26.2792 | cemented, element 4 |
| 7 | sphere | -439.91119 | 8.8464 | air |  |
| 8 | sphere | -37.254633 | 2.29374 | 1.82702 / 24.3599 | element 5 |
| 9 | sphere | 1217.0349 | 13.6472 | 1.52667 / 61.247 | cemented, element 6 |
| 10 | sphere | -43.383029 | 0.148149 | air |  |
| 11 | even asphere | -278.99031 | 4 | 1.69449 / 30.5084 | element 7, asphere |
| 12 | even asphere | -209.0885 | 15.0092 | air | asphere |
| 13 | sphere | -1374.6672 | 8.24389 | 1.71697 / 29.0729 | element 8 |
| 14 | sphere | -84.360652 | 0.1 | air |  |
| 15 | sphere | 79.479999 | 6.94749 | 1.73265 / 28.1954 | element 9 |
| 16 | sphere | 123.96593 | 61.3373 | air |  |
| 17 | sphere | 65.915793 | 2.2 | 1.839 / 33.2576 | element 10 |
| 18 | sphere | 44.473638 | 15.6857 | 1.497 / 81.5448 | cemented, element 11 |
| 19 | sphere | -192.93057 | 0.671562 | air |  |
| 20 | sphere | -76.75698 | 1.4 | 1.786 / 46.0454 | element 12 |
| 21 | sphere | 126.06012 | 24.9168 | air |  |
| 22 | sphere | 96.444517 | 4.73043 | 1.57307 / 45.7888 | element 13 |
| 23 | sphere | -48.594881 | 1.2093 | air |  |
| 24 | sphere | -80.464541 | 1.4 | 1.79652 / 45.2481 | element 14 |
| 25 | sphere | 44.456946 | 0.1 | air |  |
| 26 | sphere | 41.851112 | 7.58313 | 1.50652 / 73.4241 | element 15 |
| 27 | sphere | -26.647694 | 1.4 | 1.75677 / 48.5472 | cemented, element 16 |
| 28 | sphere | -50.387925 | 2.1 | air |  |
| 29 | cylinder | y: 55.705775, x: infinity | 4.99599 | 1.78377 / 46.2208 | element 17 |
| 30 | cylinder | y: -66.798067, x: infinity | 6.57962 | 1.6836 / 31.2937 | cemented, element 18 |
| 31 | cylinder | y: 35.267007, x: infinity | 7.03509 | air |  |
| 32 | cylinder | y: 40.19945, x: infinity | 3.5 | 1.84666 / 23.7775 | element 19 |
| 33 | cylinder | y: 90.873555, x: infinity | 12.2838 | air |  |
| 34 | cylinder | y: -139.55637, x: infinity | 2 | 1.497 / 81.5448 | element 20 |
| 35 | cylinder | y: 50.058799, x: infinity | 17.1308 | air |  |
| 36 | sphere | -26.35975 | 2.16316 | 1.72111 / 33.1145 | element 21 |
| 37 | sphere | -47.432166 | 4.28001 | air |  |
| 38 | even asphere | -59.987218 | 5 | 1.61044 / 39.7414 | element 22, asphere |
| 39 | even asphere | -35.811911 | 1.90346 | air | asphere |
| 40 | sphere | 132.04091 | 8.90721 | 1.51069 / 78.1229 | element 23 |
| 41 | sphere | -41.967198 | 37.07 | air |  |
| 42 | sphere | infinity | 40.93 | 1.51633 / 64.1411 |  |
| 43 | sphere | infinity | 2 | air |  |
| 44 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -8.51171 | -1E-06 | 4.39E-09 | -3.87E-12 | 1.31E-15 | -1.5E-19 | 0 |
| 2 | -18.4784 | -6E-06 | 1.1E-08 | -1.05E-11 | 5.3E-15 | -1.41E-18 | 1.6E-22 |
| 11 | -33.0122 | -2E-06 | -6.92E-10 | 7.55E-12 | -1.01E-14 | 6.3E-18 | -1.53E-21 |
| 12 | 10.6113 | -1E-06 | -7.3E-10 | 6.02E-12 | -7.53E-15 | 4.47E-18 | -1.03E-21 |
| 38 | -5.10786 | -4E-06 | 1.2E-09 | 4.27E-11 | -7.68E-15 | 0 | 0 |
| 39 | -3.15853 | -7E-06 | 6.19E-09 | 1.69E-11 | 3.09E-14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the image from the last surface | object at the printed distance | 2 | mm | 0.06 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Directions: y is up and down (radius R1 of the patent), x is sideways (R2). The lens table, the
  focal length and the expected values here are for y. By calculation the focal length is 28.9 mm in
  y and 21.6 mm in x, and the picture is enlarged 105 times in y and 141 times in x.
- The table prints A4 with one digit only (-0.000001 for example), which blurs the picture by 0.05
  to 0.1 mm at the edge of the display. With A4 changed inside this rounding all spots become sharp
  (0.006 mm).
- The table of the aspheres names surfaces 40 and 41, as for the longer lenses. By their radii these
  are surfaces 38 and 39.
- By calculation, light that leaves the display straight crosses the axis near surface 22, so the
  stop belongs there.
- The table was read by an AI from the text of the patent and traced before it was taken.
