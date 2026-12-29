# Zoom lens, 16 elements, 32.5 to 107.9 mm, f/4.7 to 6.4

- lens: US4756608A/example-3
- source: US4756608A
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 32.5 to 107.9
- f_number: 4.7 to 6.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.071 to -0.286

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High zoom-ratio finite-distance
zoom lens". It has 16 elements with spherical surfaces only. The focal length is 32.5 to 107.9 mm at
f/4.7 to 6.4, at a magnification of -0.071 to -0.286. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d17 | d19 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 32.5 | 4.7 | not given | 415.591 | -0.0714 | 2.3 | 17.749 | 13.031 | 50.23 |
| 2 | 107.9 | 6.4 | not given | 389.521 | -0.2857 | 27.75 | 2 | 3.45 | 76.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1320.564 | 3.4 | 1.59551 / 39.2 | element 1 |
| 2 | 68.727 | 3.292 | air |  |
| 3 | 74.591 | 12.243 | 1.618 / 63.4 | element 2 |
| 4 | -192.688 | 0.25 | air |  |
| 5 | 74.502 | 2.85 | 1.80518 / 25.4 | element 3 |
| 6 | 49.504 | 8.024 | 1.48749 / 70.1 | element 4 |
| 7 | 158.671 | 0.128 | air |  |
| 8 | 42.831 | 7.943 | 1.618 / 63.4 | element 5 |
| 9 | 140.48 | d9 | air |  |
| 10 | -684.017 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 16.28 | 1.107 | air |  |
| 12 | 34.531 | 1.4 | 1.7725 / 49.6 | element 7 |
| 13 | 18.492 | 2.291 | air |  |
| 14 | -35.897 | 1.3 | 1.6968 / 55.5 | element 8 |
| 15 | 119.666 | 0.1 | air |  |
| 16 | 29.082 | 2.5 | 1.80518 / 25.4 | element 9 |
| 17 | -150.836 | d17 | air |  |
| 18 | 39.987 | 1.7 | 1.6968 / 55.5 | element 10 |
| 19 | 95.778 | d19 | air |  |
| 20 | 15.953 | 2.4 | 1.6968 / 55.5 | element 11 |
| 21 | 36.985 | 2.074 | air |  |
| 22 | -35.833 | 1.3 | 1.53172 / 48.9 | element 12 |
| 23 | 192.527 | 3.339 | air |  |
| 24 | 37.018 | 1.5 | 1.834 / 37.2 | element 13 |
| 25 | 14.096 | 8.9 | 1.48749 / 70.1 | element 14 |
| 26 | -14.096 | 1.958 | air |  |
| 27 | -12.279 | 1.5 | 1.83481 / 42.7 | element 15 |
| 28 | -21.801 | 0.1 | air |  |
| 29 | 35.301 | 3 | 1.54072 / 47.2 | element 16 |
| 30 | 161.685 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.5 | mm | 0.13 | printed | lens table of Example 3 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.0714 |  | 0.000714 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 107.9 | mm | 0.432 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- An image height or object height Y from 9 to 21.6, not defined further.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: the distance is the printed distance from object to image, U = 575, less the lens and the
  printed back focus fB.
- Aperture: the patent prints 4.7 and 6.4 as Fe. This is probably the effective F-number, on the
  image side for the near object; the patent does not define it.
- The magnifications are printed as 1/14 and 1/3.5.
- At the long end the printed distances give a magnification of 0.2816, not 1/3.5 = 0.2857.
