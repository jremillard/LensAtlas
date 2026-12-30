# Compact two-group zoom lens with gradient glass, example 8

- lens: US5011272A/example-8
- source: US5011272A
- example: Example 8
- type: zoom lens
- elements: 6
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

| position | focal length | F-number | half field (deg) | d6 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 28.4 | 34.5 | 7.5 | 3.78578 |
| 2 | 125 | not given | not given | 20.5 | 34.6 | 3.67755 |
| 3 | 150 | 5.6 | 19.8 | 11.1 | 61.6 | 3.89936 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.249 | 8.82 | 1.77250/49.6 |  |
| 2 | -2483.232 | 1.78 | air |  |
| 3 | -83.949 | 7.1 | 1.71736/29.5 |  |
| 4 | 165.206 | 14.13 | air |  |
| 5 | 146.828 | 8.92 | 1.69680/56.5 |  |
| 6 | -73.346 | d6 | air |  |
| 7 | 174.348 | 3.43 | gradient 1 |  |
| 8 | 115.65 | 19.11 | air |  |
| 9 | -34.255 | 3.4 | 1.70154/41.2 |  |
| 10 | -64.196 | d10 | air |  |
| 11 | -98.407 | 5.43 | 1.71736/29.5 |  |
| 12 | -223.088 | d12 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | 5.77742E-05 | -3.78685E-08 | -1.58918E-11 | 1.47096E-14 |
| 1 | 0.4358 | 1.61539 | 5.35574E-05 | -8.94738E-08 | 1.24709E-10 | -1.17453E-13 |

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
