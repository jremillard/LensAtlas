# Microscope relay lens, 8 elements, NA 0.08

- lens: US9606333B2/example-6
- source: US9606333B2
- example: Example 6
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

- Object at a distance of 65.89 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.08. No expected value depends on it.
- Field: image heights up to 12.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.5127 | 15 | 1.45852 / 67.83 | element 1 |
| 2 | -33.3857 | 33.5 | air |  |
| 3 | -19.3051 | 16.67 | 1.8061 / 40.92 | element 2 |
| 4 | -39.3033 | 0.5 | air |  |
| 5 | -1044.0235 | 12.33 | 1.6134 / 44.27 | element 3 |
| 6 | 67.8995 | 8.64 | 1.43875 / 94.93 | element 4 |
| 7 | -34.8335 | 179.11 | air |  |
| 8 | infinity | -109.1 | air |  |
| 9 | 59.2425 | 8.05 | 1.43875 / 94.93 | element 5 |
| 10 | -53.3221 | 6 | 1.6134 / 44.27 | element 6 |
| 11 | -171.9572 | 1.03 | air |  |
| 12 | 39.9633 | 10.03 | 1.7859 / 44.2 | element 7 |
| 13 | infinity | 6.02 | 1.741 / 52.64 | element 8 |
| 14 | 26.3873 | 109.27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.005 | printed | text next to the table, β = 1 |
| image | distance from the last surface of the table to the paraxial image |  | 109.27 | mm | 0.437 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
