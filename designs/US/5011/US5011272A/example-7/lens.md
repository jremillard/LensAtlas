# Compact two-group zoom lens with gradient glass, example 7

- lens: US5011272A/example-7
- source: US5011272A
- example: Example 7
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
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 28.4 | 27.4 | 14.4585 |
| 2 | 125 | not given | not given | 17.6 | 37.7705 |
| 3 | 150 | 5.6 | 19.8 | 11 | 61.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.718 | 5 | 1.75500/52.3 |  |
| 2 | 3407.865 | 2.31 | air |  |
| 3 | -96.658 | 7.18 | 1.71736/29.5 |  |
| 4 | 139.691 | 16.57 | air |  |
| 5 | 110.597 | 5.24 | 1.69680/56.5 |  |
| 6 | -85.207 | d6 | air |  |
| 7 | -801.929 | 5 | 1.60311/60.7 |  |
| 8 | 185.951 | 24.16 | air |  |
| 9 | -27.079 | 3.75 | gradient 1 |  |
| 10 | -51.189 | d10 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.618 |
| 1 | 0.5876 | N01 | 3.10661E-03 |
| 1 | 0.5876 | N02 | -9.01276E-05 |
| 1 | 0.5876 | N03 | 1.24302E-06 |
| 1 | 0.5876 | N04 | -3.46162E-10 |
| 1 | 0.4358 | N00 | 1.63009 |
| 1 | 0.4358 | N01 | 3.03817E-03 |
| 1 | 0.4358 | N02 | -1.1571E-04 |
| 1 | 0.4358 | N03 | -4.91703E-07 |
| 1 | 0.4358 | N04 | 1.6955E-09 |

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
- For the lens graded along the axis the distance counts from its front vertex, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
