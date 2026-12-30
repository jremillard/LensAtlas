# Projection zoom lens with an image inside, 20 elements, 3.39 to 3.56 mm, f/2

- lens: US10295804B2/example-2
- source: US10295804B2
- example: Example 2, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 3.39 to 3.56
- f_number: 2
- half_field_deg: 71.1 to 70.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Zoom lens, projection
display device, and imaging apparatus that forms an intermediate image at a postion conjugate to a
reduction side imaging plane and causes the intermediate image to be re-imaged on a magnification
side imaging plane". It has 20 elements with 6 aspheric surfaces. The focal length is 3.39 to 3.56
mm at f/2, with a half field of 71.1 to 70.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 26. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent prints the distance rounded to 0.00. The last thickness is the paraxial
  focus.

| position | focal length | F-number | half field (deg) | d12 | d22 | d25 | d34 | d38 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.39 | 2 | 71.1 | 21.19 | 7.46 | 20.07 | 1.06 | 0.001691864 | 489.66 |
| 2 | 3.56 | 2 | 70.2 | 21.14 | 4.2 | 21.63 | 2.82 | 0.0004181292 | 489.66 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.9258 | 3.1037 | 1.53158 / 55.08 | asphere |
| 2 | -6.6674 | 9.0167 | air | asphere |
| 3 | 84.5054 | 1.8402 | 1.6968 / 55.53 |  |
| 4 | 17.3088 | 7.6118 | air |  |
| 5 | 55.8371 | 1.2407 | 1.804 / 46.58 | asphere |
| 6 | 13.9867 | 14.2116 | air |  |
| 7 | -16.1213 | 3.9488 | 1.59282 / 68.62 |  |
| 8 | -23.3208 | 0.1384 | air |  |
| 9 | -200.8834 | 5.7152 | 1.83481 / 42.72 |  |
| 10 | -49.0318 | 1.7248 | air |  |
| 11 | 107.6393 | 2.6253 | 1.90366 / 31.31 |  |
| 12 | -117.2064 | d12 | air |  |
| 13 | 48.1259 | 9.4978 | 1.497 / 81.54 |  |
| 14 | -34.6322 | 6.2104 | air |  |
| 15 | 20.9019 | 6.6271 | 1.59282 / 68.62 |  |
| 16 | -20.6672 | 1.3306 | 1.80518 / 25.46 |  |
| 17 | 20.7742 | 7.594 | 1.497 / 81.54 |  |
| 18 | -33.2183 | 3.8261 | air |  |
| 19 | 23.8746 | 3.4286 | 1.491 / 57.58 | asphere |
| 20 | 36.4478 | 25.0914 | air | asphere |
| 21 | -42.1535 | 12.205 | 1.834 / 37.16 | asphere |
| 22 | -23.7526 | d22 | air |  |
| 23 | 91.3107 | 12.4214 | 1.83481 / 42.72 |  |
| 24 | -26.5924 | 2.2066 | 1.84666 / 23.78 |  |
| 25 | -82.983 | d25 | air |  |
| 26 | 39.8212 | 6.897 | 1.89286 / 20.36 |  |
| 27 | 18.0179 | 0.8279 | air |  |
| 28 | 41.3339 | 1.3794 | 1.90366 / 31.31 |  |
| 29 | -68.8597 | 5.6332 | air |  |
| 30 | -16.9633 | 0.69 | 1.84666 / 23.78 |  |
| 31 | 22.9259 | 13.3373 | 1.59282 / 68.62 |  |
| 32 | -25.6607 | 4.3219 | air |  |
| 33 | 140.1251 | 4.8737 | 1.497 / 81.54 |  |
| 34 | -27.4746 | d34 | air |  |
| 35 | 90.2922 | 4.9518 | 1.89286 / 20.36 |  |
| 36 | -102.3716 | 12.4692 | air |  |
| 37 | infinity | 22.2759 | 1.51633 / 64.14 | plane plate |
| 38 | infinity | d38 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.709528815 | 3.798058773E-03 | -6.885504302E-05 | -1.883278153E-05 | 1.211295421E-06 | 9.500958301E-09 | -3.05457384E-09 | 5.319277527E-11 | 3.613140687E-12 | -1.240364172E-13 | -1.935834994E-15 | 1.235989682E-16 | 4.486735675E-20 | -6.54018212E-20 | 4.615195558E-22 | 1.794154872E-23 | -2.065205685E-25 | -2.008986071E-27 | 2.922379376E-29 |
| 2 | -5.04323905 | 3.194791672E-03 | -2.670595465E-04 | 2.234185033E-04 | -5.691406223E-05 | 8.154037985E-06 | -8.302890529E-07 | 6.578053012E-08 | -4.030125829E-09 | 1.79475089E-10 | -5.394196916E-12 | 1.038318003E-13 | -1.490207551E-15 | 2.785268301E-17 | -3.627412044E-19 | -6.393256552E-21 | 1.841316176E-22 | 1.321934672E-24 | -4.391912806E-26 |
| 5 | 0 | 0 | -3.041992E-05 | 0 | 1.143113269E-07 | 0 | -5.780496564E-11 | 0 | -2.991543445E-15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 19 | -115.5295623 | -5.15784099E-04 | 1.612437825E-03 | -5.021268496E-04 | 2.20523509E-05 | 9.917393534E-06 | -1.23987527E-06 | -7.895196405E-08 | 1.679931662E-08 | 3.188332036E-10 | -1.170277295E-10 | -5.715036768E-13 | 4.704578557E-13 | -1.651093693E-16 | -1.103170758E-15 | 2.133567697E-18 | 1.405676145E-18 | -2.22411763E-21 | -7.543520107E-22 |
| 20 | 2.841492782 | -9.136325157E-04 | 3.351193462E-04 | -1.124837898E-04 | -2.501751078E-05 | 8.618526637E-06 | 1.775393491E-07 | -2.263592487E-07 | 5.559284588E-09 | 3.327540172E-09 | -1.582519501E-10 | -2.801186344E-11 | 1.734127826E-12 | 1.343236366E-13 | -9.71857233E-15 | -3.40977625E-16 | 2.767864782E-17 | 3.546782701E-19 | -3.186518049E-20 |
| 21 | 0 | 0 | -1.692451806E-06 | 0 | -2.164713792E-08 | 0 | 7.537988502E-12 | 0 | 2.417331853E-15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.39 | mm | 0.0136 | printed | Table 4 |
| f_2 | focal length | position 2 | 3.56 | mm | 0.0142 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric and that the pupil lies near the space
  between the front and the rear part of the relay group. With the stop at this surface the traced
  picture is sharp up to the edge at both positions.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
