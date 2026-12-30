# Anamorphic projection lens, wide pictures from a narrower display, example 3

- lens: US8801197B2/example-3
- source: US8801197B2
- example: Tables 3 and 4 in text.md
- type: anamorphic projection lens
- elements: 24
- surfaces: sphere, even asphere, anamorphic asphere, cylinder
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens that stretches the picture sideways: a front group, a group of cylinder lenses that
act up and down only, and a rear group. One lens of the group has an anamorphic asphere. By Seiko
Epson Corporation, from the patent "Projection optical system and projector including the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR ((1-DP)
  x² + (1+DP) y²)⁵, with cx and cy one over the radii.

## System

- Object at a distance of 2999.82 from surface 1.
- Stop: not given in the text. Use surface 22. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -147.55718 | 5.23 | 1.497 / 81.5446 | element 1, asphere |
| 2 | even asphere | -115.38036 | 0.1 | air | asphere |
| 3 | sphere | 236.27845 | 4.06228 | 1.54739 / 70.8843 | element 2 |
| 4 | sphere | 29.071118 | 17.4584 | air |  |
| 5 | sphere | -51.828105 | 1.80466 | 1.61111 / 62.4836 | element 3 |
| 6 | sphere | 53.562274 | 6.55665 | 1.77019 / 27.0384 | cemented, element 4 |
| 7 | sphere | -14829.059 | 9.5123 | air |  |
| 8 | sphere | -38.328023 | 2.29374 | 1.81152 / 26.5407 | element 5 |
| 9 | sphere | 1939.5387 | 13.6472 | 1.52862 / 61.8554 | cemented, element 6 |
| 10 | sphere | -42.179666 | 1.67615 | air |  |
| 11 | even asphere | -293.02338 | 4 | 1.55426 / 50.7209 | element 7, asphere |
| 12 | even asphere | -270.54005 | 18.0813 | air | asphere |
| 13 | sphere | 735.38483 | 8.09504 | 1.70502 / 29.807 | element 8 |
| 14 | sphere | -101.3773 | 0.1 | air |  |
| 15 | sphere | 103.27033 | 6.94749 | 1.67824 / 31.7051 | element 9 |
| 16 | sphere | 238.40096 | 63.1342 | air |  |
| 17 | sphere | 64.765677 | 2.2 | 1.83924 / 32.8371 | element 10 |
| 18 | sphere | 45.29827 | 15.6857 | 1.497 / 81.5447 | cemented, element 11 |
| 19 | sphere | -171.75491 | 0.48152 | air |  |
| 20 | sphere | -88.390255 | 1.4 | 1.76838 / 47.4985 | element 12 |
| 21 | sphere | 86.511556 | 23.4769 | air |  |
| 22 | sphere | 95.437618 | 4.73043 | 1.56169 / 48.6104 | element 13 |
| 23 | sphere | -47.673678 | 1.0664 | air |  |
| 24 | sphere | -92.23708 | 1.4 | 1.79582 / 45.2992 | element 14 |
| 25 | sphere | 42.415978 | 0.361632 | air |  |
| 26 | sphere | 41.396372 | 7.58313 | 1.50422 / 75.2069 | element 15 |
| 27 | sphere | -25.845291 | 1.4 | 1.76951 / 47.4003 | cemented, element 16 |
| 28 | sphere | -49.674651 | 2.1 | air |  |
| 29 | cylinder | y: 57.467614, x: infinity | 4.99599 | 1.78051 / 46.4814 | element 17 |
| 30 | cylinder | y: -55.996515, x: infinity | 6.57962 | 1.67364 / 32.0718 | cemented, element 18 |
| 31 | cylinder | y: 36.22151, x: infinity | 7.03509 | air |  |
| 32 | cylinder | y: 38.308854, x: infinity | 3.5 | 1.84666 / 23.7775 | element 19 |
| 33 | cylinder | y: 79.587988, x: infinity | 12.2838 | air |  |
| 34 | cylinder | y: -106.87895, x: infinity | 2 | 1.497 / 81.5448 | element 20 |
| 35 | cylinder | y: 48.199181, x: infinity | 7 | air |  |
| 36 | anamorphic asphere | y: -36.929299, x: -52.817512 | 3 | 1.5119 / 69.6249 | element 21 |
| 37 | anamorphic asphere | y: -36.228742, x: -53.268649 | 6.0404 | air |  |
| 38 | sphere | -33.408609 | 2.16316 | 1.73421 / 42.0986 | element 22 |
| 39 | sphere | -76.033352 | 3.80963 | air |  |
| 40 | even asphere | -57.567745 | 5 | 1.59347 / 44.324 | element 23, asphere |
| 41 | even asphere | -36.135861 | 0.1 | air | asphere |
| 42 | sphere | 81.999511 | 8.90721 | 1.50751 / 76.8158 | element 24 |
| 43 | sphere | -47.347559 | 37.07 | air |  |
| 44 | sphere | infinity | 40.93 | 1.51633 / 64.1411 |  |
| 45 | sphere | infinity | 2 | air |  |
| 46 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -8.73661 | -1E-06 | 4.41E-09 | -3.87E-12 | 1.33E-15 | -1.21E-19 | 0 |
| 2 | -22.2994 | -6E-06 | 1.08E-08 | -1.04E-11 | 5.36E-15 | -1.41E-18 | 1.58E-22 |
| 11 | -32.5647 | -2E-06 | -6.12E-10 | 7.74E-12 | -1.01E-14 | 6.28E-18 | -1.58E-21 |
| 12 | 9.81877 | -1E-06 | -5.97E-10 | 6.04E-12 | -7.49E-15 | 4.46E-18 | -1.07E-21 |
| 40 | -5.70789 | -4E-06 | 7.15E-10 | 4.85E-11 | -1.14E-14 | 0 | 0 |
| 41 | -3.32745 | -7E-06 | 6.23E-09 | 1.89E-11 | 3.15E-14 | 0 | 0 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 36 | 0 | 0 | -1.61104532096345e-07 | 1.53730928692859e-08 | -8.26366111121835e-11 | 2.19796080429772e-13 | -3.65594107344592 | -0.051164936579482 | -0.103072185513006 | -0.0478835009342865 |
| 37 | 0 | 0 | -1.35859170346427e-07 | 1.05007456447855e-08 | -4.82557412126088e-11 | 1.20750335243526e-13 | -3.67180271195736 | -0.0439989017543781 | -0.112131426373607 | -0.0424772741753561 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the image from the last surface | object at the printed distance | 2 | mm | 0.06 | printed | Tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Directions: y is up and down (radius R1 of the patent), x is sideways (R2). The lens table, the
  focal length and the expected values here are for y. By calculation the focal length is 29.0 mm in
  y and 21.5 mm in x, and the picture is enlarged 105 times in y and 141 times in x.
- The table prints A4 with one digit only (-0.000001 for example), which blurs the picture by 0.05
  to 0.1 mm at the edge of the display. With A4 changed inside this rounding the spots become three
  times smaller, but not quite sharp.
- Example 7 (tables 11 and 12) repeats this lens. Its table has two misprints: the radius R2 of
  surface 1 has lost its minus sign, and BP of surface 37 is printed as +0.043998901754378 there.
  Only the minus sign of table 4 gives a sharp picture. K of surface 11 is -32.5674 there.
- Lens L19 can be moved by 0.07 mm to correct the astigmatism.
- By calculation, light that leaves the display straight crosses the axis near surface 22, so the
  stop belongs there.
- The table was read by an AI from the text of the patent and traced before it was taken.
