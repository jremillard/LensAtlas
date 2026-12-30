# Compact telephoto lens with a diffractive surface, 9 elements, 390 mm, f/8.2

- lens: US11204481B2/example-5
- source: US11204481B2
- example: Numerical example 5, table 5 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 390.0
- f_number: 8.2
- half_field_deg: 3.18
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
| 1 | 390 | 8.2 | 3.18 | infinity | 27.12 | 10.01 |
| 2 | 340.42 | 8.2 | 3.18 | 4750 | 11.75 | 25.37 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.475 | 10.66 | 1.48749 / 70.2 |  |
| 2 | -105.351 | 2.5 | 1.67790 / 55.3 | diffractive |
| 3 | -269.692 | 50.88 | air |  |
| 4 | -62.366 | 1.4 | 1.72825 / 28.5 |  |
| 5 | -535.67 | d5 | air |  |
| 6 | 127.047 | 1.62 | 1.51742 / 52.4 |  |
| 7 | 12888.359 | d7 | air |  |
| 8 | infinity | 3.69 | air | stop |
| 9 | -163.699 | 1.1 | 1.69680 / 55.5 |  |
| 10 | 36.526 | 3.26 | 1.51742 / 52.4 |  |
| 11 | -59.263 | 25.51 | air |  |
| 12 | -345.769 | 2.54 | 1.80610 / 33.3 |  |
| 13 | -35.434 | 1.1 | 1.77250 / 49.6 |  |
| 14 | 62.052 | 13.52 | air |  |
| 15 | 77.81 | 2.12 | 1.57501 / 41.5 |  |
| 16 | 1643.939 | 92.99 | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -4.19396E-05 | 3.13194E-09 | 2.06084E-11 | -6.06674E-14 | 4.5264E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 390 | mm | 1.56 | printed | Numerical example 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of 5 m in the patent is read as measured from the image plane; the table has
  the distance from surface 1.
- The focal length in the near position is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
