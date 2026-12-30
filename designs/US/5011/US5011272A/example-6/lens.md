# Compact two-group zoom lens with gradient glass, example 6

- lens: US5011272A/example-6
- source: US5011272A
- example: Example 6
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm camera. The front group is positive, the rear group negative; both
move forward for long focal lengths. One or two lenses are made of gradient glass, whose index
changes with the distance from the axis or along it. This saves lenses and length. The table is
scaled to a focal length of 100 at the wide end. From Canon.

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
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 28.4 | 62.5 | 2.08249 |
| 2 | 125 | not given | not given | 43.6 | 29.7087 |
| 3 | 150 | 5.6 | 19.8 | 31 | 57.3196 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.431 | 8.78 | 1.77250/49.6 |  |
| 2 | -46754.32 | 2.67 | air |  |
| 3 | -100.401 | 7.12 | 1.71736/29.5 |  |
| 4 | 151.201 | 13.83 | air |  |
| 5 | 285.661 | 8.51 | 1.69680/56.5 |  |
| 6 | -80.254 | d6 | air |  |
| 7 | -44.265 | 4.05 | gradient 1 |  |
| 8 | -44.277 | 10.72 | air |  |
| 9 | -44.65 | 3.75 | 1.70154/41.2 |  |
| 10 | -137.191 | d10 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.71736 | -4.10143E-05 | 1.25167E-07 | 4.07008E-12 | -2.19039E-13 |
| 1 | 0.4358 | 1.74915 | -3.40663E-05 | -3.75228E-08 | 3.46621E-10 | -4.10301E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 125 | mm | 0.5 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table prints N0 at 435.8 nm as 1.44915. The glass 1.71736/29.5 has 1.74915 there, as in
  example 10, so this is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
