# Compact telephoto lens with a diffractive surface, 9 elements, 780 mm, f/11

- lens: US11204481B2/example-3
- source: US11204481B2
- example: Numerical example 3, table 3 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 780.0
- f_number: 11.0
- half_field_deg: 1.59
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
| 1 | 780 | 11 | 1.59 | infinity | 75.53 | 14.68 |
| 2 | 547.48 | 11 | 1.59 | 6610.75 | 59.45 | 30.77 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.931 | 13.16 | 1.48749 / 70.2 |  |
| 2 | -176.722 | 3.5 | 1.80400 / 46.6 | diffractive |
| 3 | -331.361 | 96.7 | air |  |
| 4 | -87.176 | 2 | 1.95375 / 32.3 |  |
| 5 | -192.131 | d5 | air |  |
| 6 | 158.595 | 2.81 | 1.51633 / 64.1 |  |
| 7 | -347.032 | d7 | air |  |
| 8 | infinity | 5.53 | air | stop |
| 9 | -76.7 | 1 | 1.88300 / 40.8 |  |
| 10 | 44.414 | 4.13 | 1.51742 / 52.4 |  |
| 11 | -33.981 | 34.47 | air |  |
| 12 | -73.377 | 2.12 | 2.00069 / 25.5 |  |
| 13 | -29.742 | 1.32 | 1.77250 / 49.6 |  |
| 14 | 56.213 | 2 | air |  |
| 15 | 59.88 | 2.57 | 1.58144 / 40.8 |  |
| 16 | -238.984 | 127.73 | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -2.22456E-05 | 1.67106E-09 | 6.28781E-13 | -1.09699E-15 | 3.7865E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 780 | mm | 3.12 | printed | Numerical example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of 7 m in the patent is read as measured from the image plane; the table has
  the distance from surface 1.
- The focal length in the near position is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
