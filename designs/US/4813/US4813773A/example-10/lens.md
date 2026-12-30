# Zoom copying lens, 5 elements, 198.56 mm at 1 : 1, f/7

- lens: US4813773A/example-10
- source: US4813773A
- example: Example 10
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 188.7 to 198.56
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

| position | object distance | focal length | F-number | half field (deg) | d2 | d8 | bf |
|---|---|---|---|---|---|---|---|
| 1 | 375.073 | 198.56 | 7 | 21 | 2.5 | 2.78 | 376.4877 |
| 2 | 457.464 | not given | not given | 17 | 7.11 | 7.9 | 284.3725 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -90.236 | 4 | 1.54072 / 47.2 | element 1 |
| 2 | -208.129 | d2 | air |  |
| 3 | 63.213 | 6.61 | 1.63854 / 55.4 | element 2 |
| 4 | -128.396 | 10.02 | air |  |
| 5 | -54.634 | 2 | 1.58144 / 40.7 | element 3 |
| 6 | 55.93 | 10.02 | air |  |
| 7 | 131.315 | 6.61 | 1.63854 / 55.4 | element 4 |
| 8 | -60.939 | d8 | air |  |
| 9 | 208.129 | 4 | 1.54072 / 47.2 | element 5 |
| 10 | 90.236 | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 198.56 | mm | 0.79424 | printed | heading of example 10 |
| magnification_1 | magnification | position 1 | -1 |  | 0.004 | printed | text, figure captions |
| magnification_2 | magnification | position 2 | -0.64 |  | 0.004 | printed | text, figure captions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is a magnification of 1.0. Position 2 has the wider spaces of the table and is a
  magnification of 0.64.
- Object distances: not printed. For position 1 it is calculated for a magnification of 1. For
  position 2 it is calculated so that the distance from the original to the copy, 800.1 mm, stays
  the same as the patent asks. The magnification then comes out at 0.641, the 0.64 that the patent
  prints.
- The figures also show a magnification of 1.42. Its spaces are not printed.
- The patent gives focal lengths for the e line. The indexes are for the d line, so the calculated
  values are a little longer.
- Stop: the patent names none. Its likely place is the middle of the lens.
- Aperture: f/7 is printed without a magnification. It is given here for position 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
