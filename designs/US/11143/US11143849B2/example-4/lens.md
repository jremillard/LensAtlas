# Telephoto lens with a diffractive surface, 21 elements, 489.9 mm, f/5.88

- lens: US11143849B2/example-4
- source: US11143849B2
- example: Example 4, tables 13 to 15 in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 489.86648
- f_number: 5.88304
- half_field_deg: 2.51193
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
| 1 | 489.86648 | 5.88304 | 2.51193 | infinity | 28.11673 | 32.38327 | 42.00002 |
| 2 | 442.78 | not given | not given | 14707.686 | 30.99524 | 29.48476 | 42.00002 |
| 3 | 308.52 | not given | not given | 2720 | 45.01048 | 15.54952 | 42.00002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 177.9322 | 10.7424 | 1.487490 / 70.31 |  |
| 2 | -684.2028 | 0.1 | air |  |
| 3 | 122.4566 | 13.2172 | 1.487490 / 70.31 |  |
| 4 | -434.8886 | 3.34 | 1.612660 / 44.46 |  |
| 5 | 175.1561 | 2.5 | air |  |
| 6 | 93.5593 | 9.5 | 1.516800 / 64.13 |  |
| 7 | 182.0193 | 0.2 | 1.527800 / 33.41 |  |
| 8 | 182.0193 | 0.3 | 1.557100 / 49.74 | diffractive |
| 9 | 182.0193 | 24.6299 | air |  |
| 10 | 85.2289 | 2.7 | 1.883000 / 40.66 |  |
| 11 | 46.6951 | 9.6422 | 1.487490 / 70.31 |  |
| 12 | 167.4939 | D1 | air |  |
| 13 | 213.7194 | 3.5 | 1.647690 / 33.73 |  |
| 14 | -215.1271 | 2 | 1.719990 / 50.27 |  |
| 15 | 81.1151 | D2 | air |  |
| 16 | infinity | 4.6833 | air | stop |
| 17 | -108.6991 | 3 | 1.816000 / 46.59 |  |
| 18 | 51.7879 | 4.5 | 1.518230 / 58.82 |  |
| 19 | -47.338 | 4.5 | air |  |
| 20 | infinity | 0.5 | air |  |
| 21 | 58.5515 | 4.1845 | 1.620040 / 36.40 |  |
| 22 | -71.0652 | 2 | 1.497820 / 82.57 |  |
| 23 | 34.7292 | 3 | air |  |
| 24 | -96.6917 | 1.2 | 1.593190 / 67.90 |  |
| 25 | 57.762 | 5 | air |  |
| 26 | 36.6409 | 8.3877 | 1.575010 / 41.51 |  |
| 27 | -29.6683 | 3.2259 | 1.497820 / 82.57 |  |
| 28 | -506.0649 | 8.9942 | air |  |
| 29 | -47.7973 | 2 | 1.816000 / 46.59 |  |
| 30 | 34.9739 | 5.033 | 1.612660 / 44.46 |  |
| 31 | -108.0742 | 0.6389 | air |  |
| 32 | 61.8976 | 8.2352 | 1.581440 / 40.98 |  |
| 33 | -29.6045 | 2 | 1.808090 / 22.74 |  |
| 34 | -156.7818 | 23.3642 | air |  |
| 35 | infinity | BF | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 |
|---|---|---|
| 8 | -4.06169E-05 | 3E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 489.86648 | mm | 1.96 | printed | general data of example 4 in text.md |
| magnification_2 | magnification | position 2 | -0.03333 |  | 0.000133 | printed | table 15 in text.md |
| magnification_3 | magnification | position 3 | -0.18008 |  | 0.00072 | printed | table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths for near objects are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
