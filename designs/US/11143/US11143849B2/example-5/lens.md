# Telephoto lens with a diffractive surface, 22 elements, 587.8 mm, f/5.88

- lens: US11143849B2/example-5
- source: US11143849B2
- example: Example 5, tables 17 to 19 in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 587.82207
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
| 1 | 587.82207 | 5.88304 | 2.51193 | infinity | 23.85485 | 54.71307 | 42 |
| 2 | 523.09 | not given | not given | 17652.501 | 27.17253 | 51.39539 | 41.99968 |
| 3 | 351.65 | not given | not given | 3320.482 | 42.9601 | 35.60782 | 41.99993 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 302.4929 | 12 | 1.487490 / 70.32 |  |
| 2 | -715.9215 | 0.1 | air |  |
| 3 | 210.7157 | 15 | 1.487490 / 70.32 |  |
| 4 | -342.1326 | 5 | 1.612660 / 44.46 |  |
| 5 | 333.1726 | 5 | air |  |
| 6 | 90.803 | 10 | 1.516800 / 63.88 |  |
| 7 | 171.8616 | 0.4 | 1.527800 / 33.36 |  |
| 8 | 171.8616 | 0.6 | 1.557147 / 49.98 | diffractive |
| 9 | 171.8616 | 47.3894 | air |  |
| 10 | 80.683 | 3 | 1.883000 / 40.66 |  |
| 11 | 45.9758 | 11 | 1.487490 / 70.32 |  |
| 12 | 158.1668 | D1 | air |  |
| 13 | 163.1229 | 3.5 | 1.647690 / 33.72 |  |
| 14 | -678.8737 | 2.2 | 1.719990 / 50.27 |  |
| 15 | 75.9479 | D2 | air |  |
| 16 | infinity | 5.62 | air | stop |
| 17 | 227.5523 | 4.2 | 1.816000 / 46.59 |  |
| 18 | 43.508 | 3.6503 | 1.518230 / 58.82 |  |
| 19 | -176.3202 | 3.5 | air |  |
| 20 | infinity | 0.9168 | air |  |
| 21 | 62.2833 | 4 | 1.620040 / 36.40 |  |
| 22 | -55.1599 | 1.7 | 1.593190 / 67.90 |  |
| 23 | 38.1756 | 2.6955 | air |  |
| 24 | -129.4541 | 1.6 | 1.593190 / 67.90 |  |
| 25 | 62.2355 | 4 | air |  |
| 26 | 47.1782 | 6.3136 | 1.581440 / 40.98 |  |
| 27 | -35.5372 | 2 | 1.593190 / 67.90 |  |
| 28 | 939.6807 | 8.3679 | air |  |
| 29 | 99.9008 | 1.5 | 1.883000 / 40.66 |  |
| 30 | 28.0287 | 5.3178 | 1.612660 / 44.46 |  |
| 31 | 118.6519 | 0.1 | air |  |
| 32 | 39.8576 | 5.5971 | 1.620040 / 36.40 |  |
| 33 | -253.7914 | 1.5 | 1.922860 / 20.88 |  |
| 34 | 92.8638 | 9 | air |  |
| 35 | infinity | 1.5 | 1.516800 / 63.88 | cover glass |
| 36 | infinity | 20 | air |  |
| 37 | infinity | BF | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 |
|---|---|---|
| 8 | -3.15496E-05 | 1.94872E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 587.82207 | mm | 2.35 | printed | general data of example 5 in text.md |
| magnification_2 | magnification | position 2 | -0.03333 |  | 0.000133 | printed | table 19 in text.md |
| magnification_3 | magnification | position 3 | -0.17715 |  | 0.000709 | printed | table 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths for near objects are calculated.
- The spaces of the table add up to 328.84 mm, the patent prints a total length TL of 334.34 mm. The
  near object distances D0 of the patent (17647.0 and 3315.0 mm) start 5.5 mm in front of surface 1,
  probably at a front window that the table leaves out: with 5.5 mm added, the image distance and
  the magnification come out within 0.01 %. The table has the distances from surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
