# Telephoto lens with a diffractive surface, 22 elements, 391.7 mm, f/5.77

- lens: US11143849B2/example-1
- source: US11143849B2
- example: Example 1, tables 1 to 3 in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 391.74403
- f_number: 5.76593
- half_field_deg: 3.1248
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
| 1 | 391.74403 | 5.76593 | 3.1248 | infinity | 7.61558 | 44.58471 | 0.09999 |
| 2 | 358.48 | not given | not given | 11780.626 | 9.90206 | 42.29823 | 0.1 |
| 3 | 239.62 | not given | not given | 1775.5002 | 24.63002 | 27.62027 | 0.09999 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.529 | 9.0224 | 1.487490 / 70.32 |  |
| 2 | 3476.6214 | 0.25 | air |  |
| 3 | 108.6866 | 9.7966 | 1.487490 / 70.32 |  |
| 4 | -237.7886 | 2.5 | 1.612660 / 44.46 |  |
| 5 | 179.8167 | 2.5 | air |  |
| 6 | 80.04 | 5.4497 | 1.516800 / 64.13 |  |
| 7 | 140.7615 | 0.2 | 1.527800 / 33.36 |  |
| 8 | 140.7615 | 0.3 | 1.557147 / 49.98 | diffractive |
| 9 | 140.7615 | 15.9286 | air |  |
| 10 | 57.9333 | 2 | 1.834810 / 42.73 |  |
| 11 | 32.3388 | 9.3177 | 1.487490 / 70.32 |  |
| 12 | 90.774 | D1 | air |  |
| 13 | 132.6572 | 4.1393 | 1.647690 / 33.72 |  |
| 14 | -523.0292 | 1.7 | 1.719990 / 50.27 |  |
| 15 | 67.768 | D2 | air |  |
| 16 | infinity | 3 | air | stop |
| 17 | -434.3952 | 2 | 1.816000 / 46.59 |  |
| 18 | 23.9849 | 4.4832 | 1.518230 / 58.82 |  |
| 19 | -100.9429 | 0.1 | air |  |
| 20 | infinity | 1 | air |  |
| 21 | 397.4081 | 3.6 | 1.805180 / 25.45 |  |
| 22 | -96.5962 | 1.5 | 1.593190 / 67.90 |  |
| 23 | 69.4057 | 1.5 | air |  |
| 24 | -199.5009 | 1.5 | 1.593190 / 67.90 |  |
| 25 | 60.2877 | 4 | air |  |
| 26 | 33.8022 | 6.7774 | 1.595510 / 39.21 |  |
| 27 | -23.033 | 2 | 1.497820 / 82.57 |  |
| 28 | 49.4624 | 5 | air |  |
| 29 | 257.9794 | 2 | 1.816000 / 46.59 |  |
| 30 | 22.5049 | 4.5956 | 1.612660 / 44.46 |  |
| 31 | 76.0065 | 2.5663 | air |  |
| 32 | 38.009 | 9.7423 | 1.581440 / 40.98 |  |
| 33 | -24.5636 | 2 | 1.808090 / 22.74 |  |
| 34 | -105.7609 | 9.1491 | air |  |
| 35 | infinity | 40.5814 | air |  |
| 36 | infinity | 2 | 1.516800 / 63.88 | cover glass |
| 37 | infinity | BF | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 |
|---|---|---|
| 8 | -5E-05 | 3.46148E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 391.74403 | mm | 1.57 | printed | general data of example 1 in text.md |
| magnification_2 | magnification | position 2 | -0.03333 |  | 0.000133 | printed | table 3 in text.md |
| magnification_3 | magnification | position 3 | -0.22277 |  | 0.000891 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths for near objects are calculated.
- The spaces of the table add up to 224.50 mm, the patent prints a total length TL of 230.00 mm. The
  near object distances D0 of the patent (11775.1 and 1770.0 mm) start 5.5 mm in front of surface 1,
  probably at a front window that the table leaves out: with 5.5 mm added, the image distance and
  the magnification come out within 0.01 %. The table has the distances from surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
