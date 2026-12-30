# Zoom copying lens, 6 elements, 198.27 mm at 1 : 1, f/7

- lens: US4813773A/example-6
- source: US4813773A
- example: Example 6
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 188.6 to 198.27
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
| 1 | 374.785 | 198.27 | 7 | 21 | 3 | 3.33 | 378.3348 |
| 2 | 458.525 | not given | not given | 17 | 6.21 | 6.89 | 287.8193 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80.002 | 2.6 | 1.58144 / 40.7 | element 1 |
| 2 | -198.716 | d2 | air |  |
| 3 | 83.317 | 6.65 | 1.6968 / 55.5 | element 2 |
| 4 | -94.633 | 7.57 | air |  |
| 5 | -53.975 | 2 | 1.58267 / 46.4 | element 3 |
| 6 | -329.112 | 3.41 | air |  |
| 7 | -424.533 | 2 | 1.58267 / 46.4 | element 4 |
| 8 | 59.209 | 7.57 | air |  |
| 9 | 103.883 | 6.65 | 1.6968 / 55.5 | element 5 |
| 10 | -71.846 | d10 | air |  |
| 11 | 198.716 | 2.6 | 1.58144 / 40.7 | element 6 |
| 12 | 80.002 | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 198.27 | mm | 0.79308 | printed | heading of example 6 |
| magnification_1 | magnification | position 1 | -1 |  | 0.004 | printed | text, figure captions |
| magnification_2 | magnification | position 2 | -0.64 |  | 0.004 | printed | text, figure captions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is a magnification of 1.0. Position 2 has the wider spaces of the table and is a
  magnification of 0.64.
- Object distances: not printed. For position 1 it is calculated for a magnification of 1. For
  position 2 it is calculated so that the distance from the original to the copy, 800.5 mm, stays
  the same as the patent asks. The magnification then comes out at 0.641, the 0.64 that the patent
  prints.
- The figures also show a magnification of 1.42. Its spaces are not printed.
- The patent gives focal lengths for the e line. The indexes are for the d line, so the calculated
  values are a little longer.
- Stop: the patent names none. Its likely place is the middle of the lens.
- Aperture: f/7 is printed without a magnification. It is given here for position 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
