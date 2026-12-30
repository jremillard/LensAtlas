# Compact telephoto lens with a diffractive surface, 8 elements, 585 mm, f/10.99

- lens: US11204481B2/example-4
- source: US11204481B2
- example: Numerical example 4, table 4 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 585.0
- f_number: 10.99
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d4 | d6 |
|---|---|---|---|---|---|---|
| 1 | 585 | 10.99 | 2.12 | infinity | 46.96 | 38.13 |
| 2 | 469.73 | 10.99 | 2.12 | 5665.13 | 26.32 | 58.77 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.611 | 10.67 | 1.48749 / 70.2 |  |
| 2 | -382.988 | 49.69 | air | diffractive |
| 3 | -80.743 | 2 | 1.80610 / 33.3 |  |
| 4 | -492.1 | d4 | air |  |
| 5 | 211.302 | 2.51 | 1.51742 / 52.4 |  |
| 6 | -1159.477 | d6 | air |  |
| 7 | infinity | 5.53 | air | stop |
| 8 | -4485.184 | 1 | 1.90043 / 37.4 |  |
| 9 | 43.868 | 3.53 | 1.51742 / 52.4 |  |
| 10 | -65.315 | 31.59 | air |  |
| 11 | -78.086 | 2.04 | 2.00100 / 29.1 |  |
| 12 | -32.066 | 1.32 | 1.77250 / 49.6 |  |
| 13 | 62.309 | 2.97 | air |  |
| 14 | 65.732 | 2.51 | 1.59270 / 35.3 |  |
| 15 | -257.055 | 134.4 | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -2.71139E-05 | -5.97321E-09 | 1.5258E-11 | -2.83014E-14 | 1.67271E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 585 | mm | 2.34 | printed | Numerical example 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of 6 m in the patent is read as measured from the image plane; the table has
  the distance from surface 1.
- The focal length in the near position is calculated.
- The table prints -65.732 mm as the radius of surface 14. With it the focal length is -407 mm. With
  65.732 mm the printed focal length (585 mm), the focal length of the third group (-139.92 mm) and
  the image distance all fit, so the minus sign is a misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
