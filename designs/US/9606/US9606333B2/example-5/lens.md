# Microscope relay lens, 9 elements, NA 0.08

- lens: US9606333B2/example-5
- source: US9606333B2
- example: Example 5
- type: microscope relay lens
- elements: 9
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
apparatus". It has 9 elements with spherical surfaces only. Object and image are both at finite
distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at a distance of 97.83 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.08. No expected value depends on it.
- Field: image heights up to 12.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.6079 | 3 | 1.43875 / 94.93 | element 1 |
| 2 | -86.2899 | 74.37 | air |  |
| 3 | -18.0627 | 16.48 | 1.8061 / 40.92 | element 2 |
| 4 | -28.7029 | 0.5 | air |  |
| 5 | -310.1102 | 3.61 | 1.6134 / 44.27 | element 3 |
| 6 | 48.8016 | 6.82 | 1.43875 / 94.93 | element 4 |
| 7 | -32.1831 | 4.37 | air |  |
| 8 | -42.7554 | 12.89 | 1.51633 / 64.14 | element 5 |
| 9 | -76.1126 | 25.09 | air |  |
| 10 | infinity | 32.91 | air |  |
| 11 | 72.7056 | 8 | 1.43875 / 94.93 | element 6 |
| 12 | -56.1412 | 0.01 | air |  |
| 13 | -55.7831 | 6 | 1.6134 / 44.27 | element 7 |
| 14 | -176.4717 | 1 | air |  |
| 15 | 45.527 | 10 | 1.7859 / 44.2 | element 8 |
| 16 | infinity | 6 | 1.741 / 52.64 | element 9 |
| 17 | 33.8668 | 116.58 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.005 | printed | text next to the table, β = 1 |
| image | distance from the last surface of the table to the paraxial image |  | 116.58 | mm | 0.466 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
