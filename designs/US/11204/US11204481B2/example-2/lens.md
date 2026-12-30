# Compact telephoto lens with a diffractive surface, 9 elements, 390 mm, f/8.2

- lens: US11204481B2/example-2
- source: US11204481B2
- example: Numerical example 2, table 2 in text.md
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
| 1 | 390 | 8.2 | 3.18 | infinity | 26.47 | 15.55 |
| 2 | 328.99 | 8.2 | 3.18 | 4760.75 | 18.35 | 23.67 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.844 | 9.01 | 1.48749 / 70.2 |  |
| 2 | -303.177 | 3 | 1.80610 / 33.3 | diffractive |
| 3 | -738.7 | 47.54 | air |  |
| 4 | -65.33 | 2 | 1.90366 / 31.3 |  |
| 5 | -83.586 | d5 | air |  |
| 6 | 65.692 | 2.44 | 1.51633 / 64.1 |  |
| 7 | 135.525 | d7 | air |  |
| 8 | infinity | 5.53 | air | stop |
| 9 | -344.288 | 1 | 1.95375 / 32.3 |  |
| 10 | 31.093 | 3.35 | 1.51742 / 52.4 |  |
| 11 | -62.419 | 11.45 | air |  |
| 12 | -58.776 | 2.19 | 2.00100 / 29.1 |  |
| 13 | -23.279 | 1.32 | 1.77250 / 49.6 |  |
| 14 | 45.467 | 4.23 | air |  |
| 15 | 53.077 | 2.81 | 1.64769 / 33.8 |  |
| 16 | -153.513 | 101.37 | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -4.67285E-05 | 1.0636E-08 | -2.5428E-12 | -1.35285E-14 | 1.20444E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 390 | mm | 1.56 | printed | Numerical example 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of 5 m in the patent is read as measured from the image plane; the table has
  the distance from surface 1.
- The focal length in the near position is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
