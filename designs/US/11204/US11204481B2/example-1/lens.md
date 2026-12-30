# Compact telephoto lens with a diffractive surface, 9 elements, 585 mm, f/8.2

- lens: US11204481B2/example-1
- source: US11204481B2
- example: Numerical example 1, table 1 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 585.0
- f_number: 8.2
- half_field_deg: 2.12
- wavelength_um: 0.5876
- reading: AI

## Description

A light telephoto lens by Canon. A diffractive surface between the two lenses of the first element
(surface 2) corrects the color, so the lens can be short. The small group behind the first two
members moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 587.56 nm, first order. A negative C2 focuses. The numbers are those
  of the patent.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 | d7 |
|---|---|---|---|---|---|---|
| 1 | 585 | 8.2 | 2.12 | infinity | 35.74 | 21.1 |
| 2 | 456.62 | 8.2 | 2.12 | 5680.75 | 24.9 | 31.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.602 | 15.51 | 1.48749 / 70.2 |  |
| 2 | -209.211 | 3.5 | 1.83481 / 42.7 | diffractive |
| 3 | -738.7 | 83.55 | air |  |
| 4 | -59.111 | 2 | 1.90366 / 31.3 |  |
| 5 | -125.999 | d5 | air |  |
| 6 | 91.988 | 3.13 | 1.54072 / 47.2 |  |
| 7 | -1133.476 | d7 | air |  |
| 8 | infinity | 5.53 | air | stop |
| 9 | -100.065 | 1 | 1.90043 / 37.4 |  |
| 10 | 39.579 | 3.92 | 1.51742 / 52.4 |  |
| 11 | -39.79 | 10.22 | air |  |
| 12 | -66.97 | 2.16 | 2.00100 / 29.1 |  |
| 13 | -26.838 | 1.32 | 1.77250 / 49.6 |  |
| 14 | 53.83 | 4.67 | air |  |
| 15 | 62.566 | 2.77 | 1.59270 / 35.3 |  |
| 16 | -142.343 | 123.14 | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -3.29884E-05 | 4.36686E-09 | -7.88819E-13 | -7.31492E-16 | 3.22851E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 585 | mm | 2.34 | printed | Numerical example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of 6 m in the patent is read as measured from the image plane; the table has
  the distance from surface 1.
- The focal length in the near position is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
