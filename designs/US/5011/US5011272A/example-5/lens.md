# Compact two-group zoom lens with gradient glass, example 5

- lens: US5011272A/example-5
- source: US5011272A
- example: Example 5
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
| 1 | 100 | 4.5 | 28.4 | 35.6 | 14.3843 |
| 2 | 125 | not given | not given | 25.8 | 37.7198 |
| 3 | 150 | 5.6 | 19.8 | 19.3 | 60.9001 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.669 | 3.64 | 1.75500/52.3 |  |
| 2 | 260.12 | 4.54 | air |  |
| 3 | -57.115 | 7.06 | 1.74077/27.8 |  |
| 4 | -221.433 | 14.12 | air |  |
| 5 | 486.739 | 5.46 | gradient 1 |  |
| 6 | -59.52 | d6 | air |  |
| 7 | -234.364 | 5 | 1.60311/60.7 |  |
| 8 | 283.875 | 23.38 | air |  |
| 9 | -41.328 | 3.75 | 1.61800/63.4 |  |
| 10 | -108.239 | d10 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6968 | -1.96183E-04 | -2.46399E-07 | -2.13052E-10 | -1.86551E-12 |
| 1 | 0.4358 | 1.71205 | -1.97221E-04 | -2.43052E-07 | -2.21523E-10 | -1.63196E-12 |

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
- The table was read by an AI from the text of the patent and traced before it was taken.
