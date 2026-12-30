# Compact two-group zoom lens with gradient glass, embodiment 5

- lens: US4830476A/embodiment-5
- source: US4830476A
- example: Embodiment 5
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm camera. The front group is positive, the rear group negative, and
only four lenses are used. Three of them are made of gradient glass whose index changes with the
distance from the axis. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 36.2 | 4.5 | 11.863 | 8.16979 |
| 2 | 67.6 | 5.9 | 2.016 | 40.2716 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.2463 | 2.3376 | gradient 1 |  |
| 2 | 39.2899 | 10.9064 | air |  |
| 3 | 38.5919 | 5.0487 | gradient 2 |  |
| 4 | -21.2727 | 1.6247 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -33.1861 | 4.0409 | gradient 3 |  |
| 7 | -18.238 | 5.1625 | air |  |
| 8 | -11.8874 | 2.0367 | gradient 4 |  |
| 9 | -58.7128 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.62374 | -7.0795E-04 | 1.1777E-05 |
| 1 | 0.4358 | 1.64049 | -6.9193E-04 | 1.1928E-05 |
| 2 | 0.5876 | 1.497 | -4.5458E-04 | -2.4346E-06 |
| 2 | 0.4358 | 1.5045 | -4.384E-04 | -2.15E-06 |
| 3 | 0.5876 | 1.85026 | 8.3118E-04 | 5.4087E-07 |
| 3 | 0.4358 | 1.8845 | 8.4401E-04 | 8.8211E-07 |
| 4 | 0.5876 | 1.8061 | 1.6152E-04 | -2.3857E-06 |
| 4 | 0.4358 | 1.83115 | 1.655E-04 | -2.4684E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 67.6 | mm | 0.27 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
