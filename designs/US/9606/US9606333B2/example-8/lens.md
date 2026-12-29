# Microscope relay lens, 9 elements, NA 0.08

- lens: US9606333B2/example-8
- source: US9606333B2
- example: Example 8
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

- Object at a distance of 64.61 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.08. No expected value depends on it.
- Field: image heights up to 12.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -577.5053 | 5 | 1.497 / 81.54 | element 1 |
| 2 | -44.6177 | 4.92 | 1.65412 / 39.68 | element 2 |
| 3 | -49.518 | 77 | air |  |
| 4 | -17.3924 | 16.54 | 1.8061 / 40.92 | element 3 |
| 5 | -26.3387 | 0.5 | air |  |
| 6 | -305.9676 | 10.12 | 1.65412 / 39.68 | element 4 |
| 7 | 56.2914 | 7.95 | 1.43875 / 94.93 | element 5 |
| 8 | -49.1772 | 50.48 | air |  |
| 9 | infinity | 19.52 | air |  |
| 10 | 61.8189 | 8 | 1.43875 / 94.93 | element 6 |
| 11 | -58.1592 | 6 | 1.6134 / 44.27 | element 7 |
| 12 | -154.0789 | 1 | air |  |
| 13 | 55.4299 | 10 | 1.7859 / 44.2 | element 8 |
| 14 | infinity | 6 | 1.741 / 52.64 | element 9 |
| 15 | 37.1094 | 116.45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.005 | printed | text next to the table, β = 1 |
| image | distance from the last surface of the table to the paraxial image |  | 116.45 | mm | 0.466 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed magnification follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
