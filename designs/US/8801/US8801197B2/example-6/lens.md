# Anamorphic projection lens, wide pictures from a narrower display, example 6

- lens: US8801197B2/example-6
- source: US8801197B2
- example: Tables 9 and 10 in text.md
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
act up and down only, and a rear group. One lens of the group is curved in both directions and
aspheric in one. By Seiko Epson Corporation, from the patent "Projection optical system and
projector including the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Surfaces 36 and 37: the curve in x with its aspheric terms (use x in place of r) is turned about
  an axis parallel to x, at the distance of the radius for y.

## System

- Object at a distance of 2993.93 from surface 1.
- Stop: not given in the text. Use surface 22. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -130.88856 | 5.23 | 1.497 / 81.5448 | element 1, asphere |
| 2 | even asphere | -107.13287 | 0.121631 | air | asphere |
| 3 | sphere | 232.06293 | 4.06228 | 1.5449 / 71.3042 | element 2 |
| 4 | sphere | 29.408902 | 17.5617 | air |  |
| 5 | sphere | -49.647916 | 1.80466 | 1.61132 / 62.4618 | element 3 |
| 6 | sphere | 53.862519 | 6.80739 | 1.77688 / 26.1419 | cemented, element 4 |
| 7 | sphere | -1011.3679 | 9.6898 | air |  |
| 8 | sphere | -37.931282 | 2.29374 | 1.81208 / 25.4077 | element 5 |
| 9 | sphere | 2022.1906 | 13.6472 | 1.5285 / 60.5525 | cemented, element 6 |
| 10 | sphere | -42.718914 | 1.39578 | air |  |
| 11 | even asphere | -307.19158 | 4 | 1.5628 / 48.3139 | element 7, asphere |
| 12 | even asphere | -256.17484 | 17.8404 | air | asphere |
| 13 | sphere | 1065.7752 | 8.08263 | 1.70892 / 29.5609 | element 8 |
| 14 | sphere | -97.776445 | 0.1 | air |  |
| 15 | sphere | 98.95426 | 6.94749 | 1.6886 / 30.9252 | element 9 |
| 16 | sphere | 211.36161 | 61.1552 | air |  |
| 17 | sphere | 64.353627 | 2.2 | 1.8391 / 33.0822 | element 10 |
| 18 | sphere | 44.869634 | 15.6857 | 1.49701 / 81.5313 | cemented, element 11 |
| 19 | sphere | -182.28684 | 0.526003 | air |  |
| 20 | sphere | -87.543023 | 1.4 | 1.77168 / 47.2146 | element 12 |
| 21 | sphere | 92.135179 | 24.8716 | air |  |
| 22 | sphere | 100.93948 | 4.73043 | 1.56319 / 48.2122 | element 13 |
| 23 | sphere | -47.442607 | 1.1078 | air |  |
| 24 | sphere | -89.360722 | 1.4 | 1.79645 / 45.2529 | element 14 |
| 25 | sphere | 42.883457 | 0.1 | air |  |
| 26 | sphere | 40.852615 | 7.58313 | 1.50436 / 75.0981 | element 15 |
| 27 | sphere | -25.939961 | 1.4 | 1.76857 / 47.4819 | cemented, element 16 |
| 28 | sphere | -50.242122 | 2.1 | air |  |
| 29 | cylinder | y: 57.163041, x: infinity | 4.99599 | 1.78242 / 46.3279 | element 17 |
| 30 | cylinder | y: -57.199007, x: infinity | 6.57962 | 1.67501 / 31.9616 | cemented, element 18 |
| 31 | cylinder | y: 35.9927, x: infinity | 7.03509 | air |  |
| 32 | cylinder | y: 38.471688, x: infinity | 3.5 | 1.84663 / 23.8066 | element 19 |
| 33 | cylinder | y: 80.907668, x: infinity | 12.2838 | air |  |
| 34 | cylinder | y: -90.058682, x: infinity | 2 | 1.50338 / 77.65 | element 20 |
| 35 | cylinder | y: 51.222716, x: infinity | 7 | air |  |
| 36 | toroid | y: -44.472088, x: -51.993756 | 3 | 1.6968 / 55.5314 | element 21, asphere |
| 37 | toroid | y: -42.627037, x: -52.919778 | 6.5608 | air | asphere |
| 38 | sphere | -29.674637 | 2.16316 | 1.73151 / 38.8225 | element 22 |
| 39 | sphere | -60.153735 | 3.98833 | air |  |
| 40 | even asphere | -57.862594 | 5 | 1.60219 / 42.1942 | element 23, asphere |
| 41 | even asphere | -35.736263 | 0.1 | air | asphere |
| 42 | sphere | 92.852255 | 8.90721 | 1.51066 / 77.0073 | element 24 |
| 43 | sphere | -45.653105 | 37.07 | air |  |
| 44 | sphere | infinity | 40.93 | 1.51633 / 64.1411 |  |
| 45 | sphere | infinity | 2 | air |  |
| 46 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.96267 | -1E-06 | 4.4E-09 | -3.87E-12 | 1.33E-15 | -1.19E-19 | 0 |
| 2 | -19.6984 | -6E-06 | 1.09E-08 | -1.04E-11 | 5.35E-15 | -1.42E-18 | 1.64E-22 |
| 11 | -29.9135 | -2E-06 | -6.13E-10 | 7.69E-12 | -1.01E-14 | 6.27E-18 | -1.58E-21 |
| 12 | 10.6988 | -1E-06 | -6.25E-10 | 6.05E-12 | -7.5E-15 | 4.45E-18 | -1.07E-21 |
| 36 | 0 | -1.420397974645E-06 | -2.707145136069E-09 | -1.871923555501E-12 | 3.949454806767E-14 | 0 | 0 |
| 37 | 0 | -1.171325148838E-06 | -3.523957692188E-09 | 7.868050752358E-12 | 4.967858051918E-15 | 0 | 0 |
| 40 | -5.95365 | -4E-06 | 8.77E-10 | 4.81E-11 | -1.24E-14 | 0 | 0 |
| 41 | -3.27258 | -7E-06 | 6.21E-09 | 1.85E-11 | 3.17E-14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the image from the last surface | object at the printed distance | 2 | mm | 0.06 | printed | Tables 9 and 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Directions: y is up and down (radius R1 of the patent), x is sideways (R2). The lens table, the
  focal length and the expected values here are for y. By calculation the focal length is 28.9 mm in
  y and 21.6 mm in x, and the picture is enlarged 105 times in y and 141 times in x.
- The table prints A4 with one digit only (-0.000001 for example), which blurs the picture by 0.05
  to 0.1 mm at the edge of the display. With A4 changed inside this rounding the spots become three
  to ten times smaller.
- Surface 8 prints R2 as -37.93128, one digit less than R1.
- By calculation, light that leaves the display straight crosses the axis near surface 22, so the
  stop belongs there.
- The table was read by an AI from the text of the patent and traced before it was taken.
