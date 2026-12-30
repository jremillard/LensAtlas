# Compact two-group zoom lens with gradient glass, example 10

- lens: US5011272A/example-10
- source: US5011272A
- example: Example 10
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm camera. The front group is positive, the rear group negative; a
third, weak lens near the film stands still. One or two lenses are made of gradient glass, whose
index changes with the distance from the axis or along it. This saves lenses and length. The table
is scaled to a focal length of 100 at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d10 | d12 |
|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 35.37 | 7.58 | 1.78461 |
| 2 | 125 | not given | 21.35 | 34.7 | 1.73891 |
| 3 | 150 | 5.6 | 12 | 61.72 | 1.81555 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.654 | 8.81 | 1.77250/49.6 |  |
| 2 | -6158.092 | 2.71 | air |  |
| 3 | -88.526 | 7.02 | 1.71736/29.5 |  |
| 4 | 157.366 | 14.05 | air |  |
| 5 | 149.616 | 8.9 | 1.69680/56.5 |  |
| 6 | -75.467 | d6 | air |  |
| 7 | 221.733 | 3.43 | 1.60311/60.7 |  |
| 8 | 101.382 | 17.77 | air |  |
| 9 | -33.216 | 3.4 | 1.70154/41.2 |  |
| 10 | -55.552 | d10 | air |  |
| 11 | -85.966 | 5.42 | gradient 1 |  |
| 12 | -98.375 | d12 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.71736 | 2.88199E-04 | -1.62079E-07 | -1.13549E-11 | 3.86179E-15 |
| 1 | 0.4358 | 1.74915 | 2.88199E-04 | -1.62079E-07 | -1.13549E-11 | 3.86179E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 125 | mm | 0.5 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading and the table print focal lengths of 100, 150 and 200. The surfaces and spaces give
  100.0, 125.0 and 150.1, and most other examples have these three, so 100, 125 and 150 are used.
  The field angles in the heading belong to the longer range and are left out.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
