# Zoom lens, 19 elements, 16 to 192 mm

- lens: US4113356A/embodiment-10
- source: US4113356A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 192
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system with high zooming ratio".
It has 19 elements with spherical surfaces only. The focal length is 16 to 192 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d19 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 16 | not given | not given | 6.521 | 71.839 | 3.366 | 23.884033 |
| 2 | 55.43 | not given | not given | 51.296 | 16.4 | 14.031 | 23.88364 |
| 3 | 192 | not given | not given | 73.202 | 5.161 | 3.363 | 23.883346 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 333.278 | 3.5 | 1.7552 / 27.51 |  |
| 2 | 106.745 | 4.3 | air |  |
| 3 | 126.369 | 15 | 1.618 / 63.38 |  |
| 4 | 2112.235 | 0.2 | air |  |
| 5 | 123.752 | 15 | 1.618 / 63.38 |  |
| 6 | -416.781 | 0.2 | air |  |
| 7 | 75.824 | 9 | 1.618 / 63.38 |  |
| 8 | 92.28 | d8 | air |  |
| 9 | -160.255 | 4 | 1.6968 / 56.51 |  |
| 10 | -100 | 1.5 | 1.58921 / 41.08 |  |
| 11 | 39.727 | 3.5 | air |  |
| 12 | 394.901 | 1.5 | 1.63854 / 55.38 |  |
| 13 | 30.277 | 4 | air |  |
| 14 | -71.461 | 1 | 1.51633 / 64.15 |  |
| 15 | 25.23 | 3.5 | 1.78472 / 25.71 |  |
| 16 | 83.906 | d16 | air |  |
| 17 | -46.646 | 1.2 | 1.51633 / 64.15 |  |
| 18 | 29.574 | 2.8 | 1.53256 / 45.91 |  |
| 19 | 218.51 | d19 | air |  |
| 20 | 151.155 | 2.5 | 1.51633 / 64.15 |  |
| 21 | -61.058 | 0.1 | air |  |
| 22 | 77.522 | 2.5 | 1.51633 / 64.15 |  |
| 23 | -542.892 | 1.809 | air |  |
| 24 | 35.861 | 17 | 1.51633 / 64.15 |  |
| 25 | -27.784 | 1.8 | 1.783 / 36.15 |  |
| 26 | -98.518 | 0.5 | air |  |
| 27 | 32.787 | 13 | 1.51633 / 64.15 |  |
| 28 | 73.584 | 1.8 | 1.80518 / 25.43 |  |
| 29 | 19.69 | 18 | air |  |
| 30 | 61.395 | 5 | 1.51633 / 64.15 |  |
| 31 | -96.179 | 0.5 | air |  |
| 32 | 40.523 | 3 | 1.51633 / 64.15 |  |
| 33 | -576.814 | d33 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | embodiment 10 in text.md |
| f_2 | focal length | position 2 | 55.43 | mm | 0.222 | printed | embodiment 10 in text.md |
| f_3 | focal length | position 3 | 192 | mm | 0.768 | printed | embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: radius 6 is printed 416.781, radius 21 as 61.058, and the index of surface 14
  as 41.51633. With -416.781, -61.058 and 1.51633 the first, second and fourth group have their
  printed focal lengths (120.0, -21.0, 51.665), the zoom focal lengths come out within 0.01 percent
  and the image stays at one place.
- The printed focal lengths of the five groups follow from the table: 120 (calculated 120.00), -21
  (calculated -21.00), -76.8 (calculated -76.80), 51.665 (calculated 51.67), 57.025 (calculated
  57.02) mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the glass of surface 27 is 1.51633 / 64.15; LensAtlas had 1.51633 / 0
  before, because the Abbe number was left out in reading; the table prints it without an equals
  sign. The claim prints 64.15 for the same piece of glass.
