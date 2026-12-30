# Telephoto lens with a diffractive surface, 21 elements, 489.7 mm, f/5.75

- lens: US11143849B2/example-2
- source: US11143849B2
- example: Example 2, tables 5 to 7 in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 489.70405
- f_number: 5.75019
- half_field_deg: 2.51062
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
| 1 | 489.70405 | 5.75019 | 2.51062 | infinity | 22.24696 | 32.25305 | 64.39657 |
| 2 | 442.91 | not given | not given | 14704.229 | 25.12411 | 29.3559 | 64.40466 |
| 3 | 309.15 | not given | not given | 2720 | 39.16215 | 15.39786 | 64.43514 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 170.0946 | 12.8 | 1.487490 / 70.31 |  |
| 2 | -624.7082 | 0.1 | air |  |
| 3 | 122.1897 | 14.2 | 1.487490 / 70.31 |  |
| 4 | -397.5861 | 4.2 | 1.612660 / 44.46 |  |
| 5 | 168.6766 | 3 | air |  |
| 6 | 87.189 | 8.4 | 1.516800 / 64.13 |  |
| 7 | 159.3794 | 0.2 | 1.527800 / 33.41 |  |
| 8 | 159.3794 | 0.3 | 1.557100 / 49.74 | diffractive |
| 9 | 159.3794 | 25.8964 | air |  |
| 10 | 82.0499 | 4.0475 | 1.883000 / 40.66 |  |
| 11 | 44.0296 | 9.9231 | 1.487490 / 70.31 |  |
| 12 | 159.8899 | D1 | air |  |
| 13 | 213.6406 | 3.5 | 1.647690 / 33.73 |  |
| 14 | -289.8235 | 2 | 1.719990 / 50.27 |  |
| 15 | 81.1056 | D2 | air |  |
| 16 | infinity | 4.6833 | air | stop |
| 17 | -96.9087 | 3 | 1.816000 / 46.59 |  |
| 18 | 54.5734 | 4.5 | 1.518230 / 58.82 |  |
| 19 | -47.3825 | 4.5 | air |  |
| 20 | infinity | 0.5 | air |  |
| 21 | 63.6526 | 3.8251 | 1.620040 / 36.40 |  |
| 22 | -67.1997 | 1.2 | 1.497820 / 82.57 |  |
| 23 | 38.711 | 3 | air |  |
| 24 | -104.6546 | 1.5 | 1.593190 / 67.90 |  |
| 25 | 57.0672 | 5 | air |  |
| 26 | 36.2961 | 8.4742 | 1.575010 / 41.51 |  |
| 27 | -29.7475 | 4 | 1.497820 / 82.57 |  |
| 28 | -944.5222 | 9.8861 | air |  |
| 29 | -43.9902 | 2 | 1.816000 / 46.59 |  |
| 30 | 36.4672 | 4.946 | 1.612660 / 44.46 |  |
| 31 | -108.4507 | 0.5 | air |  |
| 32 | 69.7069 | 8.3459 | 1.581440 / 40.98 |  |
| 33 | -27.7792 | 2 | 1.808090 / 22.74 |  |
| 34 | -105.8102 | BF | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 |
|---|---|---|
| 8 | -4.25304E-05 | 3E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 489.70405 | mm | 1.96 | printed | general data of example 2 in text.md |
| magnification_2 | magnification | position 2 | -0.03333 |  | 0.000133 | printed | table 7 in text.md |
| magnification_3 | magnification | position 3 | -0.18012 |  | 0.00072 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths for near objects are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
