# Zoom copying lens, 6 elements, 198.48 mm at 1 : 1, f/7

- lens: US4813773A/example-5
- source: US4813773A
- example: Example 5
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 188.4 to 198.48
- f_number: 7
- half_field_deg: 21 to 17
- magnification: 1 to 0.64
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a copying machine, by Asahi Kogaku (Pentax). The distance from the original to the
copy stays the same while the outer negative lenses move against the positive group in the middle
and the whole lens moves along the axis. It covers magnifications of 0.64 to 1.42.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d2 | d10 | bf |
|---|---|---|---|---|---|---|---|
| 1 | 378.479 | 198.48 | 7 | 21 | 3 | 3.33 | 379.8458 |
| 2 | 448.364 | not given | not given | 17 | 19.91 | 22.12 | 274.2631 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -160.087 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | -212.768 | d2 | air |  |
| 3 | 59.136 | 6.23 | 1.734 / 51.5 | element 2 |
| 4 | -123.386 | 2.9 | air |  |
| 5 | -74.793 | 2 | 1.6393 / 44.9 | element 3 |
| 6 | 84.084 | 8.25 | air |  |
| 7 | -93.147 | 2 | 1.6393 / 44.9 | element 4 |
| 8 | 78.517 | 2.9 | air |  |
| 9 | 124.973 | 6.23 | 1.734 / 51.5 | element 5 |
| 10 | -59.12 | d10 | air |  |
| 11 | 212.768 | 2.5 | 1.80518 / 25.4 | element 6 |
| 12 | 160.087 | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 198.48 | mm | 0.79392 | printed | heading of example 5 |
| magnification_1 | magnification | position 1 | -1 |  | 0.004 | printed | text, figure captions |
| magnification_2 | magnification | position 2 | -0.64 |  | 0.004 | printed | text, figure captions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is a magnification of 1.0. Position 2 has the wider spaces of the table and is a
  magnification of 0.64.
- Object distances: not printed. For position 1 it is calculated for a magnification of 1. For
  position 2 it is calculated so that the distance from the original to the copy, 800.2 mm, stays
  the same as the patent asks. The magnification then comes out at 0.641, the 0.64 that the patent
  prints.
- The figures also show a magnification of 1.42. Its spaces are not printed.
- The patent gives focal lengths for the e line. The indexes are for the d line, so the calculated
  values are a little longer.
- Stop: the patent names none. Its likely place is the middle of the lens.
- Aperture: f/7 is printed without a magnification. It is given here for position 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
