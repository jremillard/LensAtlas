# Telephoto lens with a diffractive surface, 22 elements, 489.6 mm, f/5.77

- lens: US11143849B2/example-3
- source: US11143849B2
- example: Example 3, tables 9 to 11 in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 489.60699
- f_number: 5.77358
- half_field_deg: 2.50102
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Nikon with a diffractive surface (surface 8) between two thin resin layers on a
lens of the front group. The second group moves for focusing, a part of the third group moves
sideways against shaking.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 587.6 nm, first order. A negative C2 focuses. The numbers are those of the patent.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | D1 | D2 | BF |
|---|---|---|---|---|---|---|---|
| 1 | 489.60699 | 5.77358 | 2.50102 | infinity | 23.65867 | 31.04134 | 0.10477 |
| 2 | 442.89 | not given | not given | 14688.001 | 26.53105 | 28.15895 | 0.11361 |
| 3 | 309.86 | not given | not given | 2720 | 40.54928 | 14.21073 | 0.14305 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.9476 | 12.8 | 1.487490 / 70.32 |  |
| 2 | 1170.7859 | 0.1 | air |  |
| 3 | 138.4197 | 14.2 | 1.487490 / 70.32 |  |
| 4 | -404.244 | 4.2 | 1.612660 / 44.46 |  |
| 5 | 239.1102 | 3 | air |  |
| 6 | 119.7261 | 6 | 1.516800 / 64.13 |  |
| 7 | 182.0193 | 0.2 | 1.527800 / 33.36 |  |
| 8 | 182.0193 | 0.3 | 1.557147 / 49.98 | diffractive |
| 9 | 182.0193 | 30.5473 | air |  |
| 10 | 68.081 | 2.5 | 1.883000 / 40.66 |  |
| 11 | 42.3028 | 10.3591 | 1.487490 / 70.32 |  |
| 12 | 139.6949 | D1 | air |  |
| 13 | 160.1874 | 3.5 | 1.688930 / 31.16 |  |
| 14 | -763.1227 | 1.8 | 1.743200 / 49.26 |  |
| 15 | 72.3797 | D2 | air |  |
| 16 | infinity | 4.6833 | air | stop |
| 17 | 184.5427 | 3 | 1.902650 / 35.72 |  |
| 18 | 32.0345 | 4.5 | 1.582670 / 46.48 |  |
| 19 | -1347.592 | 4.5 | air |  |
| 20 | infinity | 0.5 | air |  |
| 21 | 108.6182 | 3.2 | 1.647690 / 33.72 |  |
| 22 | -132.3745 | 1.2 | 1.487490 / 70.32 |  |
| 23 | 51.5472 | 2.45 | air |  |
| 24 | -139.0671 | 1.3 | 1.593190 / 67.90 |  |
| 25 | 71.8302 | 5.5639 | air |  |
| 26 | 30.9587 | 6.5741 | 1.612660 / 44.46 |  |
| 27 | -29.7499 | 2 | 1.593190 / 67.90 |  |
| 28 | 27.3446 | 6.3892 | air |  |
| 29 | 38.2118 | 9.206 | 1.581440 / 40.98 |  |
| 30 | -22.9829 | 2 | 1.808090 / 22.74 |  |
| 31 | -33.7014 | 1.9429 | air |  |
| 32 | -39.4851 | 2 | 1.883000 / 40.66 |  |
| 33 | 57.7841 | 4.8763 | 1.612660 / 44.46 |  |
| 34 | -105.7143 | 27.2264 | air |  |
| 35 | infinity | 40.5814 | air |  |
| 36 | infinity | 2 | 1.516800 / 63.88 | cover glass |
| 37 | infinity | BF | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 |
|---|---|---|
| 8 | -4E-05 | 3E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 489.60699 | mm | 1.96 | printed | general data of example 3 in text.md |
| magnification_2 | magnification | position 2 | -0.03333 |  | 0.000133 | printed | table 11 in text.md |
| magnification_3 | magnification | position 3 | -0.17907 |  | 0.000716 | printed | table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths for near objects are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
