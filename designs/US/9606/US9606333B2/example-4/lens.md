# Microscope relay lens, 8 elements, NA 0.08

- lens: US9606333B2/example-4
- source: US9606333B2
- example: Example 4
- type: microscope relay lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.08
- magnification: 1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope relay lens by OLYMPUS CORPORATION from the patent "Relay optical system and microscope
apparatus". It has 8 elements with spherical surfaces only. Object and image are both at finite
distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at a distance of 32.55 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.08. No expected value depends on it.
- Field: image heights up to 12.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.7747 | 4.1 | 1.51633 / 64.14 | element 1 |
| 2 | -26.9698 | 86.46 | air |  |
| 3 | -20.8613 | 14.15 | 1.67003 / 47.23 | element 2 |
| 4 | -34.3909 | 0.1 | air |  |
| 5 | -1261.8995 | 15.54 | 1.65412 / 39.68 | element 3 |
| 6 | 69.053 | 11.93 | 1.43875 / 94.93 | element 4 |
| 7 | -38.1823 | 54.58 | air |  |
| 8 | infinity | 15.42 | air |  |
| 9 | 72.7056 | 8 | 1.43875 / 94.93 | element 5 |
| 10 | -56.1412 | 0 | air |  |
| 11 | -55.7831 | 6 | 1.6134 / 44.27 | element 6 |
| 12 | -176.4717 | 1 | air |  |
| 13 | 45.527 | 10 | 1.7859 / 44.2 | element 7 |
| 14 | infinity | 6 | 1.741 / 52.64 | element 8 |
| 15 | 33.8668 | 116.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.005 | printed | text next to the table, β = 1 |
| image | distance from the last surface of the table to the paraxial image |  | 116.5 | mm | 0.466 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
