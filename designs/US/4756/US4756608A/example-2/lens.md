# Zoom lens, 15 elements, 36.13 to 117.8 mm, f/4.7 to 6.4

- lens: US4756608A/example-2
- source: US4756608A
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 36.13 to 117.8
- f_number: 4.7 to 6.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.081 to -0.323

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High zoom-ratio finite-distance
zoom lens". It has 15 elements with spherical surfaces only. The focal length is 36.13 to 117.8 mm
at f/4.7 to 6.4, at a magnification of -0.081 to -0.323. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 | d15 | d17 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36.13 | 4.7 | not given | 406.901 | -0.0806 | 2.3 | 21.349 | 10.976 | 55.9 |
| 2 | 117.8 | 6.4 | not given | 380.566 | -0.3226 | 28.63 | 2.5 | 3.5 | 82.23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.138 | 3.5 | 1.60342 / 38 | element 1 |
| 2 | 58.686 | 3.989 | air |  |
| 3 | 63.616 | 12 | 1.618 / 63.4 | element 2 |
| 4 | -465.854 | 0.1 | air |  |
| 5 | 90.013 | 2.85 | 1.80518 / 25.4 | element 3 |
| 6 | 54.096 | 8 | 1.48749 / 70.1 | element 4 |
| 7 | 169.871 | 0.2 | air |  |
| 8 | 45.588 | 7.9 | 1.618 / 63.4 | element 5 |
| 9 | 198.737 | d9 | air |  |
| 10 | 2818.623 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 13.866 | 3.373 | air |  |
| 12 | -43.348 | 1.4 | 1.7725 / 49.6 | element 7 |
| 13 | 43.348 | 0.411 | air |  |
| 14 | 25.982 | 2.7 | 1.80518 / 25.4 | element 8 |
| 15 | -220.685 | d15 | air |  |
| 16 | 44.514 | 1.7 | 1.6968 / 55.5 | element 9 |
| 17 | 101.824 | d17 | air |  |
| 18 | 16.552 | 2.4 | 1.6968 / 55.5 | element 10 |
| 19 | 28.403 | 3.22 | air |  |
| 20 | -22.1 | 1.4 | 1.53172 / 48.9 | element 11 |
| 21 | -43.52 | 2.528 | air |  |
| 22 | 48.045 | 1.5 | 1.834 / 37.2 | element 12 |
| 23 | 16.043 | 8.5 | 1.48749 / 70.1 | element 13 |
| 24 | -16.043 | 3.603 | air |  |
| 25 | -13.443 | 1.5 | 1.8061 / 40.9 | element 14 |
| 26 | -22.439 | 0.1 | air |  |
| 27 | 39.713 | 3.2 | 1.54814 / 45.8 | element 15 |
| 28 | 309.057 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.13 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.0806 |  | 0.000806 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 117.8 | mm | 0.471 | printed | lens table of Example 2 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.3226 |  | 0.00323 | printed | lens table of Example 2 in text.md |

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
- The magnifications are printed as 1/12.4 and 1/3.1.
