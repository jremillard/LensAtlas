# Zoom lens, 16 elements, 36.3 to 121.8 mm, f/4.7 to 6.4

- lens: US4756608A/example-1
- source: US4756608A
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 36.3 to 121.8
- f_number: 4.7 to 6.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.081 to -0.323

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High zoom-ratio finite-distance
zoom lens". It has 16 elements with spherical surfaces only. The focal length is 36.3 to 121.8 mm at
f/4.7 to 6.4, at a magnification of -0.081 to -0.323. The table gives 2 positions.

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
| 1 | 36.3 | 4.7 | not given | 406.743 | -0.0806 | 2.3 | 20.505 | 11.618 | 55.9 |
| 2 | 121.8 | 6.4 | not given | 380.646 | -0.3226 | 28.42 | 2.5 | 3.5 | 82 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.718 | 3.5 | 1.60342 / 38 | element 1 |
| 2 | 63.584 | 1.956 | air |  |
| 3 | 67 | 11.3 | 1.618 / 63.4 | element 2 |
| 4 | -722.505 | 0.25 | air |  |
| 5 | 77.216 | 2.85 | 1.80518 / 25.4 | element 3 |
| 6 | 48.651 | 8.2 | 1.48749 / 70.1 | element 4 |
| 7 | 143.202 | 0.2 | air |  |
| 8 | 45.47 | 7.9 | 1.618 / 63.4 | element 5 |
| 9 | 194.955 | d9 | air |  |
| 10 | -1608.176 | 1.5 | 1.7725 / 49.6 | element 6 |
| 11 | 15 | 1.333 | air |  |
| 12 | 31.514 | 1.45 | 1.6968 / 55.5 | element 7 |
| 13 | 20.769 | 2.223 | air |  |
| 14 | -42.3 | 1.4 | 1.6968 / 55.5 | element 8 |
| 15 | 73.875 | 0.1 | air |  |
| 16 | 26.65 | 2.7 | 1.80518 / 25.4 | element 9 |
| 17 | -725.128 | d17 | air |  |
| 18 | 45.821 | 1.7 | 1.6968 / 55.5 | element 10 |
| 19 | 125.182 | d19 | air |  |
| 20 | 19.823 | 2.4 | 1.6968 / 55.5 | element 11 |
| 21 | 47.326 | 2.834 | air |  |
| 22 | -25.362 | 1.4 | 1.53172 / 48.9 | element 12 |
| 23 | -45.096 | 3.776 | air |  |
| 24 | 106.198 | 1.5 | 1.834 / 37.2 | element 13 |
| 25 | 17.35 | 8.5 | 1.48749 / 70.1 | element 14 |
| 26 | -17.35 | 4.162 | air |  |
| 27 | -15.6 | 1.5 | 1.8061 / 40.9 | element 15 |
| 28 | -26.112 | 0.1 | air |  |
| 29 | 46.238 | 3.2 | 1.54814 / 45.8 | element 16 |
| 30 | -184.648 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.145 | printed | lens table of Example 1 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.0806 |  | 0.000806 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 121.8 | mm | 0.487 | printed | lens table of Example 1 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.3226 |  | 0.00323 | printed | lens table of Example 1 in text.md |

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
