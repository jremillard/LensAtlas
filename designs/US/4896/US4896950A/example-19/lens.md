# Zoom lens, 19 elements, 35 to 333.04 mm, f/4 to 5.6

- lens: US4896950A/example-19
- source: US4896950A
- example: Example 19 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 333.04
- f_number: 4 to 5.6
- half_field_deg: 31 to 3.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 19 elements with spherical surfaces only. The focal length is 35 to 333.04 mm at f/4 to 5.6,
with a half field of 31 to 3.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d28 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35 | 4 | 31 | 2.5 | 40.4 | 5.4 | 36.7 | 78.42338 |
| 2 | 119.21 | not given | not given | 38.1 | 21.4 | 51.7 | 9.4 | 78.51174 |
| 3 | 333.04 | 5.6 | 3.7 | 58.5 | 0.6 | 78.4 | 3.7 | 78.33096 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.4 | 3.3 | 1.72047 / 34.7 | element 1 |
| 2 | 64.43 | 11 | 1.497 / 81.6 | element 2 |
| 3 | -934.34 | 0.1 | air |  |
| 4 | 61.92 | 8.5 | 1.497 / 81.6 | element 3 |
| 5 | 320.76 | d5 | air |  |
| 6 | 75.37 | 1.8 | 1.883 / 40.8 | element 4 |
| 7 | 22 | 6.2 | air |  |
| 8 | -97.53 | 1.5 | 1.883 / 40.8 | element 5 |
| 9 | 68.97 | 1.8 | air |  |
| 10 | 43.13 | 4 | 1.84666 / 23.9 | element 6 |
| 11 | -172.88 | 2.6 | air |  |
| 12 | -34.87 | 1.5 | 1.883 / 40.8 | element 7 |
| 13 | 77.99 | 3.8 | 1.84666 / 23.9 | element 8 |
| 14 | -104.93 | d14 | air |  |
| 15 | -355.96 | 4 | 1.53256 / 45.9 | element 9 |
| 16 | -84.01 | 0.1 | air |  |
| 17 | 125.28 | 4 | 1.53256 / 45.9 | element 10 |
| 18 | -427.41 | 0.1 | air |  |
| 19 | 70.79 | 4 | 1.49388 / 66.1 | element 11 |
| 20 | 346.6 | 0.1 | air |  |
| 21 | 41.97 | 6 | 1.51742 / 52.4 | element 12 |
| 22 | 413.1 | 2 | 1.84666 / 23.9 | element 13 |
| 23 | 40.31 | 3.5 | air |  |
| 24 | 214.65 | 4.5 | 1.755 / 52.3 | element 14 |
| 25 | -106.94 | d25 | air |  |
| 26 | -71.65 | 4 | 1.84666 / 23.9 | element 15 |
| 27 | -32.56 | 1.5 | 1.883 / 40.8 | element 16 |
| 28 | -455.82 | d28 | air |  |
| 29 | -457.21 | 6 | 1.7725 / 49.6 | element 17 |
| 30 | -65.4 | 1 | air |  |
| 31 | 98.36 | 9 | 1.49388 / 66.1 | element 18 |
| 32 | -59.2 | 2 | 1.84666 / 23.9 | element 19 |
| 33 | -205.61 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 1.2 | printed | Example 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints F = 35 for the shortest focal length; the numbers give 36.04, 119.2 and 333.0.
  The ratios of table 7 (f1/FT = 0.33, |f2/FT| = 0.065) fit 333, so the heading is taken for a
  misprint and the tolerance is wide.
- The table was read by an AI from the text of the patent and traced before it was taken.
